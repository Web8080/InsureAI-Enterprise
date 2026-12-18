from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy import func, or_
from sqlalchemy.orm import Session
from .. import models
from ..db import get_db
from ..deps import err, list_response, paginate, require, serialize
from ..security import audit
from ..services import emit, notify_customer, process_outbox, refresh_warehouse, transition_claim
from .domain import get_claim

router = APIRouter(tags=["staff"])


class AssignIn(BaseModel):
    assignee: str


class DecisionIn(BaseModel):
    decision: str  # approved partially_approved rejected
    reason: str = ""
    amount: float = 0


class TransitionIn(BaseModel):
    status: str
    note: str = ""


@router.get("/staff/claims")
def staff_claims(page: int = 1, page_size: int = 20, status: str = "", q: str = "", assigned_to: str = "",
                 db: Session = Depends(get_db), user=Depends(require("claim:read"))):
    query = db.query(models.Claim)
    if status: query = query.filter_by(status=status)
    if assigned_to: query = query.filter_by(assigned_to=assigned_to)
    if q: query = query.filter(or_(models.Claim.claim_number.ilike(f"%{q}%"), models.Claim.description.ilike(f"%{q}%")))
    items, meta = paginate(query.order_by(models.Claim.created_at.desc()), page, page_size)
    return list_response(items, meta)


@router.post("/staff/claims/{claim_id}/assign")
def assign_claim(claim_id: str, body: AssignIn, db: Session = Depends(get_db), user=Depends(require("claim:write"))):
    claim = get_claim(db, user, claim_id)
    claim.assigned_to = body.assignee
    db.add(models.ClaimTimeline(claim_id=claim.id, event_type="assigned", description=f"Assigned to {body.assignee}", actor=user.email))
    audit(db, user, "claim.assigned", "claim", claim.id, {"assignee": body.assignee})
    db.commit()
    return serialize(claim)


@router.post("/staff/claims/{claim_id}/transition")
def claim_transition(claim_id: str, body: TransitionIn, db: Session = Depends(get_db), user=Depends(require("claim:write"))):
    claim = get_claim(db, user, claim_id)
    transition_claim(db, claim, body.status, user, body.note)
    process_outbox(db)
    audit(db, user, "claim.transition", "claim", claim.id, {"to": body.status})
    db.commit()
    return serialize(claim)


@router.post("/staff/claims/{claim_id}/investigate")
def investigate(claim_id: str, db: Session = Depends(get_db), user=Depends(require("claim:write"))):
    claim = get_claim(db, user, claim_id)
    if claim.status in ("triaged", "under_review", "evidence_required", "reopened", "appeal"):
        transition_claim(db, claim, "investigation", user, "Investigation started")
    elif claim.status != "investigation":
        raise err("invalid_transition", f"Cannot investigate from {claim.status}", 409)
    audit(db, user, "claim.investigation_started", "claim", claim.id)
    db.commit()
    return serialize(claim)


@router.post("/staff/claims/{claim_id}/decision")
def claim_decision(claim_id: str, body: DecisionIn, db: Session = Depends(get_db), user=Depends(require("claim:decide"))):
    if body.decision not in ("approved", "partially_approved", "rejected"):
        raise err("validation", "decision must be approved, partially_approved or rejected", 422)
    claim = get_claim(db, user, claim_id)
    # walk to a decidable state if needed, respecting the state machine
    if claim.status == "submitted":
        transition_claim(db, claim, "triaged", user)
    if claim.status == "triaged":
        transition_claim(db, claim, "under_review", user)
    transition_claim(db, claim, body.decision, user, body.reason or f"Decision: {body.decision}")
    claim.decision = body.decision
    claim.decision_reason = body.reason
    claim.approved_amount = body.amount if body.decision != "rejected" else 0
    emit(db, "ClaimDecided", {"claim_id": claim.id, "decision": body.decision})
    process_outbox(db)
    audit(db, user, "claim.decision", "claim", claim.id, {"decision": body.decision, "amount": body.amount})
    db.commit()
    return serialize(claim)


@router.post("/staff/claims/{claim_id}/settlement")
def claim_settlement(claim_id: str, db: Session = Depends(get_db), user=Depends(require("claim:decide"))):
    claim = get_claim(db, user, claim_id)
    transition_claim(db, claim, "settlement", user, "Settlement in progress")
    pay = models.Payment(customer_id=claim.customer_id, claim_id=claim.id, amount=claim.approved_amount,
                         direction="outbound", status="pending", reference=f"CLM-PAY-{claim.claim_number}")
    db.add(pay); db.flush()
    audit(db, user, "claim.settlement_started", "claim", claim.id, {"payment_id": pay.id})
    db.commit()
    out = serialize(claim); out["payment"] = serialize(pay)
    return out


@router.post("/staff/claims/{claim_id}/close")
def claim_close(claim_id: str, db: Session = Depends(get_db), user=Depends(require("claim:write"))):
    claim = get_claim(db, user, claim_id)
    transition_claim(db, claim, "closed", user, "Claim closed")
    audit(db, user, "claim.closed", "claim", claim.id)
    db.commit()
    return serialize(claim)


@router.post("/staff/claims/{claim_id}/reopen")
def claim_reopen(claim_id: str, db: Session = Depends(get_db), user=Depends(require("claim:write"))):
    claim = get_claim(db, user, claim_id)
    transition_claim(db, claim, "reopened", user, "Claim reopened")
    db.commit()
    return serialize(claim)


# ---- underwriting ----
class UWIn(BaseModel):
    customer_id: str = ""
    product: str = "motor"
    risk_factors: dict = {}


@router.get("/underwriting/applications")
def list_uw(page: int = 1, page_size: int = 20, status: str = "", db: Session = Depends(get_db),
            user=Depends(require("underwriting:read"))):
    q = db.query(models.UnderwritingApplication)
    if status: q = q.filter_by(status=status)
    items, meta = paginate(q.order_by(models.UnderwritingApplication.created_at.desc()), page, page_size)
    return list_response(items, meta)


@router.post("/underwriting/applications", status_code=201)
def create_uw(body: UWIn, db: Session = Depends(get_db), user=Depends(require("underwriting:read"))):
    # simple transparent rating: base by product, loadings from declared factors
    base = {"motor": 650, "home": 420, "life": 380, "health": 900, "travel": 140}.get(body.product, 500)
    loading = 1 + 0.15 * int(body.risk_factors.get("claims_history", 0) or 0)
    app = models.UnderwritingApplication(customer_id=body.customer_id, product=body.product,
                                         risk_factors=body.risk_factors, quoted_premium=round(base * loading, 2),
                                         assigned_to=user.email)
    db.add(app); db.flush()
    audit(db, user, "underwriting.created", "underwriting_application", app.id)
    db.commit()
    return serialize(app)


@router.get("/underwriting/applications/{app_id}")
def uw_detail(app_id: str, db: Session = Depends(get_db), user=Depends(require("underwriting:read"))):
    app = db.query(models.UnderwritingApplication).filter_by(id=app_id).first()
    if not app: raise err("not_found", "Application not found", 404)
    return serialize(app)


class UWDecisionIn(BaseModel):
    decision: str  # approved declined referred
    reason: str = ""


@router.post("/underwriting/applications/{app_id}/decision")
def uw_decision(app_id: str, body: UWDecisionIn, db: Session = Depends(get_db), user=Depends(require("underwriting:decide"))):
    app = db.query(models.UnderwritingApplication).filter_by(id=app_id).first()
    if not app: raise err("not_found", "Application not found", 404)
    if body.decision not in ("approved", "declined", "referred"):
        raise err("validation", "Invalid decision", 422)
    app.decision = body.decision; app.decision_reason = body.reason; app.status = body.decision
    audit(db, user, "underwriting.decision", "underwriting_application", app.id, {"decision": body.decision})
    db.commit()
    return serialize(app)


# ---- fraud ----
@router.get("/fraud/alerts")
def fraud_alerts(page: int = 1, page_size: int = 20, status: str = "", db: Session = Depends(get_db),
                 user=Depends(require("fraud:read"))):
    q = db.query(models.FraudAlert)
    if status: q = q.filter_by(status=status)
    items, meta = paginate(q.order_by(models.FraudAlert.score.desc()), page, page_size)
    return list_response(items, meta)


@router.get("/fraud/alerts/{alert_id}")
def fraud_alert_detail(alert_id: str, db: Session = Depends(get_db), user=Depends(require("fraud:read"))):
    a = db.query(models.FraudAlert).filter_by(id=alert_id).first()
    if not a: raise err("not_found", "Alert not found", 404)
    return serialize(a)


class InvestigationIn(BaseModel):
    findings: str = ""
    outcome: str = ""


@router.post("/fraud/alerts/{alert_id}/investigations", status_code=201)
def create_investigation(alert_id: str, body: InvestigationIn, db: Session = Depends(get_db), user=Depends(require("fraud:write"))):
    a = db.query(models.FraudAlert).filter_by(id=alert_id).first()
    if not a: raise err("not_found", "Alert not found", 404)
    inv = models.FraudInvestigation(alert_id=a.id, investigator=user.email, findings=body.findings, outcome=body.outcome)
    a.status = "investigating"
    db.add(inv); db.flush()
    audit(db, user, "fraud.investigation_created", "fraud_alert", a.id)
    db.commit()
    return serialize(inv)


@router.get("/fraud/investigations")
def list_investigations(db: Session = Depends(get_db), user=Depends(require("fraud:read"))):
    return {"items": [serialize(r) for r in db.query(models.FraudInvestigation).order_by(models.FraudInvestigation.created_at.desc()).limit(50).all()]}


@router.patch("/fraud/alerts/{alert_id}")
def update_alert(alert_id: str, body: dict, db: Session = Depends(get_db), user=Depends(require("fraud:write"))):
    a = db.query(models.FraudAlert).filter_by(id=alert_id).first()
    if not a: raise err("not_found", "Alert not found", 404)
    if "status" in body: a.status = body["status"]
    audit(db, user, "fraud.alert_updated", "fraud_alert", a.id, body)
    db.commit()
    return serialize(a)


# ---- reports and analytics (real numbers only) ----
def _claims_report(db):
    return {"total_claims": db.query(models.Claim).count(),
            "by_status": {s: c for s, c in db.query(models.Claim.status, func.count()).group_by(models.Claim.status)},
            "by_type": {s: c for s, c in db.query(models.Claim.claim_type, func.count()).group_by(models.Claim.claim_type)},
            "estimated_total": db.query(func.sum(models.Claim.estimated_amount)).scalar() or 0,
            "approved_total": db.query(func.sum(models.Claim.approved_amount)).scalar() or 0,
            "synthetic_data": True}


@router.get("/reports/claims")
def report_claims(db: Session = Depends(get_db), user=Depends(require("report:read"))):
    audit(db, user, "report.exported", "report", "claims"); db.commit()
    return _claims_report(db)


@router.get("/reports/underwriting")
def report_uw(db: Session = Depends(get_db), user=Depends(require("report:read"))):
    return {"total": db.query(models.UnderwritingApplication).count(),
            "by_status": {s: c for s, c in db.query(models.UnderwritingApplication.status, func.count()).group_by(models.UnderwritingApplication.status)},
            "avg_quoted_premium": db.query(func.avg(models.UnderwritingApplication.quoted_premium)).scalar() or 0,
            "synthetic_data": True}


@router.get("/reports/ai")
def report_ai(db: Session = Depends(get_db), user=Depends(require("report:read"))):
    return {"ai_runs": db.query(models.AIRun).count(),
            "escalations": db.query(models.AIRun).filter_by(escalated=True).count(),
            "pending_approvals": db.query(models.Approval).filter_by(status="pending").count(),
            "avg_confidence": db.query(func.avg(models.AIRun.confidence)).scalar() or 0,
            "total_cost": db.query(func.sum(models.AIRun.cost)).scalar() or 0,
            "cost_note": "Local provider cost is 0"}


@router.get("/reports/security")
def report_security(db: Session = Depends(get_db), user=Depends(require("report:read"))):
    return {"security_events": db.query(models.SecurityEvent).count(),
            "by_type": {s: c for s, c in db.query(models.SecurityEvent.event_type, func.count()).group_by(models.SecurityEvent.event_type)},
            "audit_events": db.query(models.AuditEvent).count()}


@router.get("/reports/data")
def report_data(db: Session = Depends(get_db), user=Depends(require("report:read"))):
    return {"pipeline_runs": db.query(models.PipelineRun).count(),
            "quality_checks": db.query(models.DataQualityResult).count(),
            "quality_passed": db.query(models.DataQualityResult).filter_by(passed=True).count(),
            "catalog_datasets": db.query(models.CatalogEntry).count()}


@router.get("/analytics/overview")
def analytics_overview(db: Session = Depends(get_db), user=Depends(require("report:read"))):
    metrics = db.query(models.WarehouseMetric).all()
    if not metrics:
        refresh_warehouse(db); db.commit()
        metrics = db.query(models.WarehouseMetric).all()
    return {"source": "warehouse_metrics", "metrics": [{"metric": m.metric, "dimension": m.dimension, "value": m.value} for m in metrics],
            "synthetic_data": True}


@router.get("/analytics/claims")
def analytics_claims(db: Session = Depends(get_db), user=Depends(require("report:read"))):
    return _claims_report(db)


@router.post("/analytics/refresh")
def analytics_refresh(db: Session = Depends(get_db), user=Depends(require("data:write"))):
    out = refresh_warehouse(db)
    audit(db, user, "analytics.warehouse_refreshed", "warehouse", "", out)
    db.commit()
    return out
