from . import models
from .deps import err

TRANSITIONS = {
    "draft": ["submitted", "closed"],
    "submitted": ["triaged", "evidence_required", "closed"],
    "triaged": ["under_review", "evidence_required", "investigation"],
    "under_review": ["evidence_required", "investigation", "approved", "partially_approved", "rejected"],
    "evidence_required": ["under_review", "investigation", "submitted"],
    "investigation": ["under_review", "approved", "partially_approved", "rejected"],
    "approved": ["settlement"],
    "partially_approved": ["settlement"],
    "rejected": ["appeal", "closed"],
    "settlement": ["closed"],
    "closed": ["reopened"],
    "reopened": ["under_review", "investigation"],
    "appeal": ["under_review", "investigation", "approved", "partially_approved", "rejected"],
}
# decision is a phase reached via approved/partially_approved/rejected statuses


def transition_claim(db, claim, new_status, actor, note=""):
    allowed = TRANSITIONS.get(claim.status, [])
    if new_status not in allowed:
        raise err("invalid_transition", f"Cannot move claim from {claim.status} to {new_status}", 409,
                  {"from": claim.status, "to": new_status, "allowed": allowed})
    old = claim.status
    claim.status = new_status
    db.add(models.ClaimTimeline(claim_id=claim.id, event_type="status_change",
                                description=note or f"Status changed from {old} to {new_status}",
                                actor=getattr(actor, "email", str(actor))))
    emit(db, "ClaimStatusChanged", {"claim_id": claim.id, "from": old, "to": new_status})
    notify_customer(db, claim.customer_id, "Claim update",
                    f"Your claim {claim.claim_number} is now {new_status.replace('_', ' ')}.", "claim", claim.id)
    return claim


def emit(db, event_type, payload):
    ev = models.OutboxEvent(event_type=event_type, payload=payload)
    db.add(ev)
    db.flush()
    return ev


def notify_customer(db, customer_id, title, body, related_type="", related_id=""):
    n = models.Notification(customer_id=customer_id or "", title=title, body=body,
                            related_type=related_type, related_id=related_id)
    db.add(n)
    # also link to user account if one exists for this customer
    if customer_id:
        u = db.query(models.User).filter_by(customer_id=customer_id).first()
        if u:
            n.user_id = u.id
    db.flush()
    return n


def process_outbox(db):
    """In-process worker: turns outbox events into tasks/notifications. Idempotent per event."""
    pending = db.query(models.OutboxEvent).filter_by(processed=False).all()
    count = 0
    for ev in pending:
        p = ev.payload or {}
        if ev.event_type == "ClaimCreated":
            db.add(models.Task(title=f"Triage new claim {p.get('claim_number','')}",
                               assignee="claims@example.test", priority="high",
                               related_type="claim", related_id=p.get("claim_id", "")))
        elif ev.event_type == "ApprovalRequested":
            db.add(models.Task(title=f"Review AI approval {p.get('approval_id','')}",
                               assignee="manager@example.test", priority="high",
                               related_type="approval", related_id=p.get("approval_id", "")))
        elif ev.event_type == "FraudAlertRaised":
            db.add(models.Task(title="Review fraud risk signal", assignee="fraud@example.test",
                               priority="high", related_type="fraud_alert", related_id=p.get("alert_id", "")))
        ev.processed = True
        count += 1
    db.flush()
    return count


def refresh_warehouse(db):
    """Warehouse refresh hook. Data pipeline may replace this; computes real aggregates."""
    from sqlalchemy import func
    db.query(models.WarehouseMetric).delete()
    metrics = []
    def add(name, dim, val):
        m = models.WarehouseMetric(metric=name, dimension=dim, value=float(val or 0))
        db.add(m); metrics.append(m)
    add("claims_total", "all", db.query(models.Claim).count())
    for status, cnt in db.query(models.Claim.status, func.count()).group_by(models.Claim.status):
        add("claims_by_status", status, cnt)
    for product, cnt in db.query(models.Policy.product, func.count()).group_by(models.Policy.product):
        add("policies_by_product", product, cnt)
    add("policies_total", "all", db.query(models.Policy).count())
    add("customers_total", "all", db.query(models.Customer).count())
    add("premium_total", "all", db.query(func.sum(models.Policy.premium)).scalar())
    add("claims_estimated_total", "all", db.query(func.sum(models.Claim.estimated_amount)).scalar())
    add("claims_approved_total", "all", db.query(func.sum(models.Claim.approved_amount)).scalar())
    add("fraud_alerts_open", "all", db.query(models.FraudAlert).filter_by(status="open").count())
    add("ai_runs_total", "all", db.query(models.AIRun).count())
    add("ai_escalations", "all", db.query(models.AIRun).filter_by(escalated=True).count())
    add("approvals_pending", "all", db.query(models.Approval).filter_by(status="pending").count())
    run = models.PipelineRun(pipeline="warehouse_refresh", status="success",
                             rows_in=db.query(models.Claim).count(), rows_out=len(metrics),
                             details={"source": "operational_db", "synthetic_data": True})
    db.add(run)
    db.flush()
    return {"metrics_written": len(metrics), "pipeline_run_id": run.id}
