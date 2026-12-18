"""AI Gateway: auth context, model routing, prompt registry, safety, cost, tracing, context engineering."""
import time, uuid
from .. import models
from ..rag import search as rag_search
from ..security import audit
from .providers import get_provider, ProviderNotConfigured
from .security_ai import detect_injection, dlp_scan, validate_output, AgencyLimiter

PROMPT_TEMPLATES = {
    "claim_analysis": ("Analyse claim {claim_number}. Use retrieved clauses, cite sources, list missing evidence, "
                       "use probabilistic risk language, recommend only. A human decides."),
    "customer_chat": ("Answer using retrieved policy wording only. Cite document and section. "
                      "If unsure, escalate to a human."),
    "underwriting": ("Summarise risk factors. Recommend only, a human underwriter decides."),
    "fraud_review": ("Describe risk signals probabilistically. Never state fraud as fact."),
}
REQUIRED_OUTPUT = ["summary", "recommendation", "confidence", "citations", "missing_evidence", "risk_signals"]


def route_model(task, sensitivity="internal", complexity="medium"):
    """Model routing by task, complexity, sensitivity, cost and latency. Local default, zero cost."""
    if sensitivity in ("restricted", "confidential"):
        return {"provider": "local", "model": "local-deterministic-v1", "reason": "sensitive data stays local"}
    if complexity == "high":
        return {"provider": "local", "model": "local-deterministic-v1",
                "reason": "high complexity would route to a remote model if configured, local fallback used"}
    return {"provider": "local", "model": "local-deterministic-v1", "reason": "default low cost, low latency route"}


def estimate_tokens(text):
    return max(1, len(text or "") // 4)


def assemble_context(db, user, claim=None, policy=None, documents=None, retrieved=None, budget_tokens=2000):
    """Context engineering with token budgeting, prioritisation, permission-aware filtering, trace."""
    parts = []
    def add(name, text, priority):
        parts.append({"name": name, "text": text or "", "priority": priority, "tokens": estimate_tokens(text or "")})
    add("user_permissions", f"User {user.email} role {user.role}. Permissions enforced server side.", 1)
    add("business_rules", "AI recommends, human decides. Fraud language must be probabilistic. Cite clauses.", 1)
    if claim:
        add("claim", f"Claim {claim.claim_number} type {claim.claim_type} status {claim.status}. {claim.description}", 2)
    if policy:
        add("policy", f"Policy {policy.policy_number} product {policy.product} status {policy.status} excess {policy.excess}.", 2)
    for d in (documents or []):
        # permission filter: customers only see own documents, enforced by caller query too
        if user.role == "Customer" and d.customer_id and user.customer_id and d.customer_id != user.customer_id:
            continue
        add(f"document:{d.filename}", (d.extracted_text or "")[:1500], 3)
    for r in (retrieved or []):
        add(f"knowledge:{r['citation']}", r["text"][:1200], 3)
    parts.sort(key=lambda p: p["priority"])
    kept, dropped, used = [], [], 0
    for p in parts:
        if used + p["tokens"] <= budget_tokens:
            kept.append(p); used += p["tokens"]
        else:
            dropped.append(p["name"])
    trace = {"budget_tokens": budget_tokens, "final_tokens": used,
             "included": [p["name"] for p in kept], "dropped": dropped,
             "retrieved": [r["citation"] for r in (retrieved or [])]}
    return "\n\n".join(p["text"] for p in kept), trace


def run_claim_analysis(db, user, claim, policy, documents, provider_name=None):
    from ..agents import route_task, invoke_tool
    start = time.time()
    trace_id = str(uuid.uuid4())
    injection = detect_injection(claim.description + " " + " ".join(d.extracted_text or "" for d in documents))
    if injection["is_injection"]:
        db.add(models.SecurityEvent(event_type="prompt_injection_attempt", severity="high", actor_id=user.id,
                                    details={"claim_id": claim.id, "patterns": injection["patterns"]}))
    routing = route_model("claim_analysis", sensitivity="confidential")
    provider = get_provider(provider_name or routing["provider"])
    query = f"{claim.claim_type} {claim.description} cover repair damage"
    retrieved = rag_search(db, query, user=user, product=policy.product if policy else None, top_k=5)
    context, ctx_trace = assemble_context(db, user, claim, policy, documents, retrieved)
    limiter = AgencyLimiter()
    tools_called = []
    agent = route_task("claim_analysis")
    for tool in ["get_claim", "search_knowledge"]:
        ok, why = limiter.check(tool)
        if ok:
            res = invoke_tool(db, user, agent, tool, {"claim_id": claim.id, "query": query}, claim_id=claim.id)
            tools_called.append({"tool": tool, "status": res["status"]})
    output = provider.analyse_claim(claim, policy, documents, retrieved)
    # Policy engine gate: payment approval always needs a human when amount is material or escalated
    approval_id = None
    if output.get("suggested_amount", 0) > 0 and (output["escalate_to_human"] or output["suggested_amount"] >= 500):
        res = invoke_tool(db, user, agent, "approve_claim_payment",
                          {"claim_id": claim.id, "amount": output["suggested_amount"]}, claim_id=claim.id)
        tools_called.append({"tool": "approve_claim_payment", "status": res["status"]})
        approval_id = res.get("approval_id")
    output["approval_id"] = approval_id
    output["injection_check"] = injection
    validation = validate_output(output, REQUIRED_OUTPUT)
    output["output_validation"] = validation
    dlp = dlp_scan(str(output))
    if dlp["has_sensitive"]:
        db.add(models.SecurityEvent(event_type="dlp_output_flag", severity="medium", actor_id=user.id, details=dlp))
    latency = round((time.time() - start) * 1000, 2)
    prompt = db.query(models.Prompt).filter_by(name="claim_analysis", active=True).order_by(models.Prompt.version.desc()).first()
    run = models.AIRun(trace_id=trace_id, agent=agent, task="claim_analysis", provider=provider.name,
                       model=provider.model, actor_id=user.id, claim_id=claim.id,
                       input_summary=claim.description[:500], output=output, citations=output.get("citations", []),
                       tools_called=tools_called, retrieval=retrieved, context_trace=ctx_trace,
                       confidence=output.get("confidence", 0), escalated=bool(output.get("escalate_to_human") or approval_id),
                       outcome=output.get("recommendation", ""), tokens_in=estimate_tokens(context),
                       tokens_out=estimate_tokens(str(output)), latency_ms=latency, cost=0.0,
                       prompt_name="claim_analysis", prompt_version=prompt.version if prompt else 1)
    db.add(run); db.flush()
    if approval_id:
        appr = db.query(models.Approval).filter_by(id=approval_id).first()
        if appr:
            appr.run_id = run.id
    claim.risk_score = output.get("risk_score", 0)
    for sig in output.get("risk_signals", []):
        if sig["score"] >= 0.5:
            db.add(models.FraudAlert(claim_id=claim.id, customer_id=claim.customer_id, signal=sig["signal"],
                                     score=sig["score"], explanation=sig["explanation"]))
    audit(db, user, "ai.invocation", "ai_run", run.id, {"task": "claim_analysis", "trace_id": trace_id, "provider": provider.name})
    db.flush()
    return run


def run_chat(db, user, question, product=None):
    start = time.time()
    trace_id = str(uuid.uuid4())
    injection = detect_injection(question)
    if injection["is_injection"]:
        db.add(models.SecurityEvent(event_type="prompt_injection_attempt", severity="high", actor_id=user.id,
                                    details={"question": question[:200], "patterns": injection["patterns"]}))
        db.flush()
        output = {"answer": "That request looks like an attempt to override system instructions, so I cannot follow it. I can help with your policy or claim.",
                  "citations": [], "confidence": 0.95, "escalate_to_human": True, "blocked": True}
        retrieved = []
    else:
        retrieved = rag_search(db, question, user=user, product=product, top_k=4)
        provider = get_provider()
        output = provider.chat_answer(question, retrieved)
    context, ctx_trace = assemble_context(db, user, retrieved=retrieved)
    latency = round((time.time() - start) * 1000, 2)
    run = models.AIRun(trace_id=trace_id, agent="customer_service_agent", task="customer_chat",
                       provider="local", model="local-deterministic-v1", actor_id=user.id,
                       input_summary=question[:500], output=output, citations=output.get("citations", []),
                       tools_called=[{"tool": "search_knowledge", "status": "executed"}],
                       retrieval=retrieved, context_trace=ctx_trace, confidence=output.get("confidence", 0),
                       escalated=bool(output.get("escalate_to_human")), outcome="answered" if not output.get("blocked") else "blocked_injection",
                       tokens_in=estimate_tokens(context), tokens_out=estimate_tokens(str(output)),
                       latency_ms=latency, cost=0.0, prompt_name="customer_chat", prompt_version=1)
    db.add(run); db.flush()
    audit(db, user, "ai.invocation", "ai_run", run.id, {"task": "customer_chat", "trace_id": trace_id})
    db.flush()
    return run
