from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy import func
from sqlalchemy.orm import Session
from .. import models
from ..agents import AGENTS, TOOLS, invoke_tool
from ..ai_gateway import run_chat, run_claim_analysis
from ..ai_gateway.providers import ProviderNotConfigured
from ..db import get_db
from ..deps import current_user, err, list_response, paginate, require, serialize
from ..evaluation import run_evaluation
from ..rag import ingest_document, search as rag_search
from ..security import audit, has_permission
from ..services import notify_customer, process_outbox, transition_claim
from .domain import get_claim

router = APIRouter(prefix="/ai", tags=["ai"])


class AnalyseIn(BaseModel):
    claim_id: str
    provider: str = ""


class ReviewIn(BaseModel):
    approval_id: str
    decision: str  # approve reject modify request_info escalate
    note: str = ""
    modified_amount: float = 0


class RagSearchIn(BaseModel):
    query: str
    product: str = ""
    top_k: int = 5


class RagIngestIn(BaseModel):
    title: str
    content: str
    product: str = ""
    section: str = ""
    source: str = "policy_wording"


class ChatIn(BaseModel):
    message: str
    product: str = ""


class ToolIn(BaseModel):
    agent: str
    tool: str
    args: dict = {}


def apply_approval_decision(db, user, approval, decision, note, modified_amount=0):
    mapping = {"approve": "approved", "reject": "rejected", "modify": "modified",
               "request_info": "info_requested", "escalate": "escalated"}
    if decision not in mapping:
        raise err("validation", "decision must be approve, reject, modify, request_info or escalate", 422)
    if approval.status != "pending":
        raise err("conflict", f"Approval already {approval.status}", 409)
    approval.status = mapping[decision]
    approval.decided_by = user.email
    approval.decision_note = note
    approval.feedback = note
    claim = db.query(models.Claim).filter_by(id=approval.claim_id).first() if approval.claim_id else None
    if decision in ("approve", "modify") and claim and approval.action_type == "approve_claim_payment":
        amount = modified_amount if decision == "modify" and modified_amount else \
            float((approval.proposed_action.get("args") or {}).get("amount", 0))
        claim.approved_amount = amount
        claim.decision = "approved"
        # walk state machine to approved, then settlement, respecting transitions
        steps = {"submitted": ["triaged", "under_review"], "triaged": ["under_review"],
                  "evidence_required": ["under_review"], "investigation": [], "under_review": [],
                  "reopened": ["under_review"], "appeal": []}
        for step in steps.get(claim.status, []):
            transition_claim(db, claim, step, user)
        if claim.status in ("under_review", "investigation", "appeal"):
            transition_claim(db, claim, "approved", user, note or "Approved by human reviewer")
        if claim.status == "approved":
            transition_claim(db, claim, "settlement", user, "Settlement started after human approval")
            db.add(models.Payment(customer_id=claim.customer_id, claim_id=claim.id, amount=amount,
                                  direction="outbound", status="pending",
                                  reference=f"CLM-PAY-{claim.claim_number}"))
        notify_customer(db, claim.customer_id, "Claim approved",
                        f"Your claim {claim.claim_number} was approved for GBP {amount:,.2f}. Settlement is in progress.",
                        "claim", claim.id)
    elif decision == "reject" and claim:
        notify_customer(db, claim.customer_id, "Claim update",
                        f"A reviewer needs to discuss your claim {claim.claim_number}. {note}", "claim", claim.id)
    elif decision == "request_info" and claim:
        notify_customer(db, claim.customer_id, "More information needed",
                        f"We need more information for claim {claim.claim_number}. {note}", "claim", claim.id)
    process_outbox(db)
    audit(db, user, "ai.approval_decision", "approval", approval.id, {"decision": decision})
    return approval


@router.post("/analyse")
def analyse(body: AnalyseIn, db: Session = Depends(get_db), user=Depends(require("ai:analyse"))):
    claim = get_claim(db, user, body.claim_id)
    policy = db.query(models.Policy).filter_by(id=claim.policy_id).first() if claim.policy_id else None
    docs = db.query(models.Document).filter_by(owner_type="claim", owner_id=claim.id).all()
    try:
        run = run_claim_analysis(db, user, claim, policy, docs, provider_name=body.provider or None)
    except ProviderNotConfigured as e:
        db.rollback()
        raise err("provider_not_configured", str(e), 503)
    db.commit()
    return {"run_id": run.id, "trace_id": run.trace_id, "agent": run.agent, "provider": run.provider,
            "output": run.output, "citations": run.citations, "confidence": run.confidence,
            "escalated": run.escalated, "latency_ms": run.latency_ms, "cost": run.cost,
            "approval_id": run.output.get("approval_id")}


@router.post("/review")
def review(body: ReviewIn, db: Session = Depends(get_db), user=Depends(require("ai:review"))):
    approval = db.query(models.Approval).filter_by(id=body.approval_id).first()
    if not approval:
        raise err("not_found", "Approval not found", 404)
    apply_approval_decision(db, user, approval, body.decision, body.note, body.modified_amount)
    db.commit()
    return serialize(approval)


@router.get("/runs")
def runs(page: int = 1, page_size: int = 20, task: str = "", db: Session = Depends(get_db), user=Depends(require("ai:read"))):
    q = db.query(models.AIRun)
    if task: q = q.filter_by(task=task)
    items, meta = paginate(q.order_by(models.AIRun.created_at.desc()), page, page_size)
    return list_response(items, meta)


@router.get("/runs/{run_id}")
def run_detail(run_id: str, db: Session = Depends(get_db), user=Depends(require("ai:read"))):
    run = db.query(models.AIRun).filter_by(id=run_id).first() or db.query(models.AIRun).filter_by(trace_id=run_id).first()
    if not run:
        raise err("not_found", "AI run not found", 404)
    return serialize(run)


@router.get("/approvals")
def approvals(page: int = 1, page_size: int = 20, status: str = "pending", db: Session = Depends(get_db),
              user=Depends(require("ai:read"))):
    q = db.query(models.Approval)
    if status: q = q.filter_by(status=status)
    items, meta = paginate(q.order_by(models.Approval.created_at.desc()), page, page_size)
    return list_response(items, meta)


@router.post("/approvals/{approval_id}/decision")
def approval_decision(approval_id: str, body: ReviewIn, db: Session = Depends(get_db), user=Depends(require("ai:review"))):
    approval = db.query(models.Approval).filter_by(id=approval_id).first()
    if not approval:
        raise err("not_found", "Approval not found", 404)
    apply_approval_decision(db, user, approval, body.decision, body.note, body.modified_amount)
    db.commit()
    return serialize(approval)


@router.get("/agents")
def agents(user=Depends(current_user)):
    return {"items": AGENTS}


@router.get("/tools")
def tools(user=Depends(current_user)):
    return {"items": TOOLS}


@router.post("/tools/invoke")
def tool_invoke(body: ToolIn, db: Session = Depends(get_db), user=Depends(require("ai:read"))):
    res = invoke_tool(db, user, body.agent, body.tool, body.args, claim_id=body.args.get("claim_id", ""))
    audit(db, user, "ai.tool_invoked", "tool", body.tool, {"agent": body.agent, "status": res["status"]})
    process_outbox(db)
    db.commit()
    return res


@router.get("/models")
def ai_models(db: Session = Depends(get_db), user=Depends(require("ai:read"))):
    return {"items": [serialize(r) for r in db.query(models.AIModel).all()]}


@router.get("/prompts")
def prompts(db: Session = Depends(get_db), user=Depends(require("ai:read"))):
    return {"items": [serialize(r) for r in db.query(models.Prompt).order_by(models.Prompt.name, models.Prompt.version).all()]}


class PromptIn(BaseModel):
    name: str
    template: str
    task: str = ""


@router.post("/prompts", status_code=201)
def create_prompt_version(body: PromptIn, db: Session = Depends(get_db), user=Depends(require("governance:write"))):
    latest = db.query(models.Prompt).filter_by(name=body.name).order_by(models.Prompt.version.desc()).first()
    version = (latest.version + 1) if latest else 1
    db.query(models.Prompt).filter_by(name=body.name).update({"active": False})
    p = models.Prompt(name=body.name, version=version, template=body.template, task=body.task or body.name, active=True)
    db.add(p); db.flush()
    audit(db, user, "ai.prompt_version_created", "prompt", p.id, {"name": body.name, "version": version})
    db.commit()
    return serialize(p)


@router.post("/rag/search")
def rag_search_endpoint(body: RagSearchIn, db: Session = Depends(get_db), user=Depends(current_user)):
    results = rag_search(db, body.query, user=user, product=body.product or None, top_k=body.top_k)
    audit(db, user, "ai.rag_search", "knowledge", "", {"query": body.query, "results": len(results)})
    db.commit()
    return {"query": body.query, "items": results}


@router.post("/rag/ingest", status_code=201)
def rag_ingest(body: RagIngestIn, db: Session = Depends(get_db), user=Depends(require("governance:write"))):
    doc = ingest_document(db, body.title, body.content, source=body.source, product=body.product, section=body.section)
    audit(db, user, "ai.rag_ingest", "knowledge_document", doc.id)
    db.commit()
    return serialize(doc)


@router.get("/observability/summary")
def observability(db: Session = Depends(get_db), user=Depends(require("ai:read"))):
    return {"runs": db.query(models.AIRun).count(),
            "by_task": {s: c for s, c in db.query(models.AIRun.task, func.count()).group_by(models.AIRun.task)},
            "by_provider": {s: c for s, c in db.query(models.AIRun.provider, func.count()).group_by(models.AIRun.provider)},
            "escalations": db.query(models.AIRun).filter_by(escalated=True).count(),
            "avg_latency_ms": db.query(func.avg(models.AIRun.latency_ms)).scalar() or 0,
            "avg_confidence": db.query(func.avg(models.AIRun.confidence)).scalar() or 0,
            "tokens_in": db.query(func.sum(models.AIRun.tokens_in)).scalar() or 0,
            "tokens_out": db.query(func.sum(models.AIRun.tokens_out)).scalar() or 0,
            "total_cost": db.query(func.sum(models.AIRun.cost)).scalar() or 0,
            "cost_note": "Local provider cost is 0, labelled",
            "pending_approvals": db.query(models.Approval).filter_by(status="pending").count(),
            "security_events": db.query(models.SecurityEvent).count()}


@router.get("/evaluations")
def evaluations(db: Session = Depends(get_db), user=Depends(require("ai:read"))):
    return {"items": [serialize(r) for r in db.query(models.EvaluationRun).order_by(models.EvaluationRun.created_at.desc()).limit(20).all()]}


@router.post("/evaluations/run")
def evaluations_run(db: Session = Depends(get_db), user=Depends(current_user)):
    if not (has_permission(user, "ai:evaluate") or has_permission(user, "ai:read")):
        raise err("forbidden", "Missing permission ai:evaluate", 403)
    run = run_evaluation(db, user=user)
    audit(db, user, "ai.evaluation_run", "evaluation", run.id, {"passed_gate": run.passed_gate})
    db.commit()
    return serialize(run)


@router.post("/chat")
def chat(body: ChatIn, db: Session = Depends(get_db), user=Depends(current_user)):
    if not (has_permission(user, "ai:chat") or has_permission(user, "ai:read")):
        raise err("forbidden", "Missing permission ai:chat", 403)
    run = run_chat(db, user, body.message, product=body.product or None)
    db.commit()
    return {"run_id": run.id, "trace_id": run.trace_id, **run.output}
