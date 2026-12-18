import hashlib, os, re, secrets
from fastapi import APIRouter, Depends, File, Query, UploadFile
from fastapi.responses import FileResponse
from pydantic import BaseModel
from sqlalchemy import func, or_
from sqlalchemy.orm import Session
from .. import models
from ..ai_gateway.providers import LocalDeterministicProvider
from ..config import get_settings
from ..db import get_db
from ..deps import current_user, err, list_response, paginate, require, serialize
from ..security import audit, has_permission
from ..services import emit, notify_customer, process_outbox, refresh_warehouse, transition_claim

router = APIRouter(tags=["domain"])

ALLOWED_EXT = {".pdf", ".txt", ".jpg", ".jpeg", ".png", ".docx"}
MAGIC = {".pdf": b"%PDF", ".jpg": b"\xff\xd8\xff", ".jpeg": b"\xff\xd8\xff", ".png": b"\x89PNG", ".docx": b"PK"}
EICAR = b"EICAR-STANDARD-ANTIVIRUS-TEST-FILE"


def own_customer_id(user):
    return user.customer_id


def check_claim_access(db, user, claim):
    if user.role == "Customer" and claim.customer_id != user.customer_id:
        raise err("not_found", "Claim not found", 404)  # IDOR-proof: do not leak existence
    if user.role not in ("Customer",) and not has_permission(user, "claim:read"):
        raise err("forbidden", "Missing permission claim:read", 403)


def get_claim(db, user, claim_id):
    claim = db.query(models.Claim).filter_by(id=claim_id).first()
    if not claim:
        # also allow claim number lookup for staff
        claim = db.query(models.Claim).filter_by(claim_number=claim_id).first()
    if not claim:
        raise err("not_found", "Claim not found", 404)
    check_claim_access(db, user, claim)
    return claim


# ---- dashboards ----
@router.get("/customer/dashboard")
def customer_dashboard(db: Session = Depends(get_db), user=Depends(require("customer:read"))):
    cid = user.customer_id
    policies = db.query(models.Policy).filter_by(customer_id=cid).all() if cid else []
    claims = db.query(models.Claim).filter_by(customer_id=cid).all() if cid else []
    notifs = db.query(models.Notification).filter_by(customer_id=cid).order_by(models.Notification.created_at.desc()).limit(10).all() if cid else []
    return {"policies": [serialize(p) for p in policies], "claims": [serialize(c) for c in claims],
            "notifications": [serialize(n) for n in notifs],
            "summary": {"policy_count": len(policies), "open_claims": sum(1 for c in claims if c.status not in ("closed", "rejected"))}}


@router.get("/staff/dashboard")
def staff_dashboard(db: Session = Depends(get_db), user=Depends(require("staff:read"))):
    return {"claims_by_status": {s: c for s, c in db.query(models.Claim.status, func.count()).group_by(models.Claim.status)},
            "open_fraud_alerts": db.query(models.FraudAlert).filter_by(status="open").count(),
            "pending_approvals": db.query(models.Approval).filter_by(status="pending").count(),
            "open_tasks": db.query(models.Task).filter_by(status="open").count(),
            "policies": db.query(models.Policy).count(), "customers": db.query(models.Customer).count(),
            "recent_claims": [serialize(c) for c in db.query(models.Claim).order_by(models.Claim.created_at.desc()).limit(6).all()],
            "outstanding_tasks": [serialize(x) for x in db.query(models.Task).filter_by(status="open").limit(6).all()],
            "fraud_alerts": [serialize(x) for x in db.query(models.FraudAlert).filter_by(status="open").limit(6).all()],
            "synthetic_data": True}


# ---- policies ----
class PolicyIn(BaseModel):
    customer_id: str = ""
    product: str
    premium: float = 0
    excess: float = 250
    sum_insured: float = 0
    start_date: str = ""
    end_date: str = ""
    cover_details: dict = {}


@router.get("/policies")
def list_policies(page: int = 1, page_size: int = 20, product: str = "", status: str = "",
                  db: Session = Depends(get_db), user=Depends(current_user)):
    q = db.query(models.Policy)
    if user.role == "Customer":
        q = q.filter_by(customer_id=user.customer_id)
    elif not has_permission(user, "policy:read"):
        raise err("forbidden", "Missing permission policy:read", 403)
    if product: q = q.filter_by(product=product)
    if status: q = q.filter_by(status=status)
    items, meta = paginate(q.order_by(models.Policy.created_at.desc()), page, page_size)
    return list_response(items, meta)


@router.post("/policies", status_code=201)
def create_policy(body: PolicyIn, db: Session = Depends(get_db), user=Depends(current_user)):
    cid = body.customer_id or user.customer_id
    if user.role == "Customer":
        cid = user.customer_id
    elif not has_permission(user, "policy:write"):
        raise err("forbidden", "Missing permission policy:write", 403)
    if not cid:
        raise err("validation", "customer_id required", 422)
    p = models.Policy(policy_number=f"POL-{secrets.randbelow(900000)+100000}", customer_id=cid,
                      product=body.product, premium=body.premium, excess=body.excess,
                      sum_insured=body.sum_insured, start_date=body.start_date, end_date=body.end_date,
                      cover_details=body.cover_details, synthetic=False)
    db.add(p); db.flush()
    audit(db, user, "policy.created", "policy", p.id)
    db.commit()
    return serialize(p)


def get_policy(db, user, policy_id):
    p = db.query(models.Policy).filter_by(id=policy_id).first() or db.query(models.Policy).filter_by(policy_number=policy_id).first()
    if not p or (user.role == "Customer" and p.customer_id != user.customer_id):
        raise err("not_found", "Policy not found", 404)
    return p


@router.get("/policies/{policy_id}")
def policy_detail(policy_id: str, db: Session = Depends(get_db), user=Depends(current_user)):
    p = get_policy(db, user, policy_id)
    audit(db, user, "policy.accessed", "policy", p.id); db.commit()
    return serialize(p)


@router.patch("/policies/{policy_id}")
def policy_update(policy_id: str, body: dict, db: Session = Depends(get_db), user=Depends(require("policy:write"))):
    p = get_policy(db, user, policy_id)
    for k in ("premium", "excess", "sum_insured", "status", "end_date"):
        if k in body: setattr(p, k, body[k])
    audit(db, user, "policy.updated", "policy", p.id, {"fields": list(body.keys())})
    db.commit()
    return serialize(p)


@router.get("/policies/{policy_id}/documents")
def policy_documents(policy_id: str, db: Session = Depends(get_db), user=Depends(current_user)):
    p = get_policy(db, user, policy_id)
    rows = db.query(models.Document).filter_by(owner_type="policy", owner_id=p.id).all()
    return {"items": [serialize(r) for r in rows]}


class ChangeIn(BaseModel):
    change_type: str
    details: str = ""


@router.post("/policies/{policy_id}/change-requests", status_code=201)
def create_change(policy_id: str, body: ChangeIn, db: Session = Depends(get_db), user=Depends(current_user)):
    p = get_policy(db, user, policy_id)
    cr = models.ChangeRequest(policy_id=p.id, requested_by=user.email, change_type=body.change_type, details=body.details)
    db.add(cr); db.flush()
    audit(db, user, "policy.change_requested", "policy", p.id)
    db.commit()
    return serialize(cr)


@router.get("/policies/{policy_id}/change-requests")
def list_changes(policy_id: str, db: Session = Depends(get_db), user=Depends(current_user)):
    p = get_policy(db, user, policy_id)
    return {"items": [serialize(r) for r in db.query(models.ChangeRequest).filter_by(policy_id=p.id).all()]}


# ---- claims ----
class ClaimIn(BaseModel):
    policy_id: str = ""
    claim_type: str = "motor_accident"
    incident_date: str = ""
    description: str
    location: str = ""
    estimated_amount: float = 0
    submit: bool = True


@router.post("/claims", status_code=201)
def create_claim(body: ClaimIn, db: Session = Depends(get_db), user=Depends(require("claim:create"))):
    policy = None
    if body.policy_id:
        policy = get_policy(db, user, body.policy_id)
    cid = user.customer_id if user.role == "Customer" else (policy.customer_id if policy else user.customer_id)
    if not cid:
        raise err("validation", "A customer is required to create a claim", 422)
    claim = models.Claim(claim_number=f"CLM-{secrets.randbelow(900000)+100000}", customer_id=cid,
                         policy_id=policy.id if policy else None, claim_type=body.claim_type,
                         status="draft", incident_date=body.incident_date, description=body.description,
                         location=body.location, estimated_amount=body.estimated_amount, synthetic=False)
    db.add(claim); db.flush()
    db.add(models.ClaimTimeline(claim_id=claim.id, event_type="fnol", description="First notification of loss received", actor=user.email))
    emit(db, "ClaimCreated", {"claim_id": claim.id, "claim_number": claim.claim_number})
    if body.submit:
        transition_claim(db, claim, "submitted", user, "Claim submitted")
    process_outbox(db)
    audit(db, user, "claim.created", "claim", claim.id, {"claim_number": claim.claim_number})
    db.commit()
    return serialize(claim)


@router.get("/claims")
def list_claims(page: int = 1, page_size: int = 20, status: str = "", claim_type: str = "", q: str = "",
                db: Session = Depends(get_db), user=Depends(current_user)):
    query = db.query(models.Claim)
    if user.role == "Customer":
        query = query.filter_by(customer_id=user.customer_id)
    elif not has_permission(user, "claim:read"):
        raise err("forbidden", "Missing permission claim:read", 403)
    if status: query = query.filter_by(status=status)
    if claim_type: query = query.filter_by(claim_type=claim_type)
    if q: query = query.filter(or_(models.Claim.claim_number.ilike(f"%{q}%"), models.Claim.description.ilike(f"%{q}%")))
    items, meta = paginate(query.order_by(models.Claim.created_at.desc()), page, page_size)
    return list_response(items, meta)


@router.get("/claims/{claim_id}")
def claim_detail(claim_id: str, db: Session = Depends(get_db), user=Depends(current_user)):
    claim = get_claim(db, user, claim_id)
    audit(db, user, "claim.accessed", "claim", claim.id); db.commit()
    out = serialize(claim)
    out["documents"] = [serialize(d) for d in db.query(models.Document).filter_by(owner_type="claim", owner_id=claim.id).all()]
    return out


@router.get("/claims/{claim_id}/timeline")
def claim_timeline(claim_id: str, db: Session = Depends(get_db), user=Depends(current_user)):
    claim = get_claim(db, user, claim_id)
    rows = db.query(models.ClaimTimeline).filter_by(claim_id=claim.id).order_by(models.ClaimTimeline.created_at.asc()).all()
    return {"items": [serialize(r) for r in rows]}


class MessageIn(BaseModel):
    body: str


@router.get("/claims/{claim_id}/messages")
def claim_messages(claim_id: str, db: Session = Depends(get_db), user=Depends(current_user)):
    claim = get_claim(db, user, claim_id)
    return {"items": [serialize(r) for r in db.query(models.ClaimMessage).filter_by(claim_id=claim.id).order_by(models.ClaimMessage.created_at).all()]}


@router.post("/claims/{claim_id}/messages", status_code=201)
def post_claim_message(claim_id: str, body: MessageIn, db: Session = Depends(get_db), user=Depends(require("message:send"))):
    claim = get_claim(db, user, claim_id)
    m = models.ClaimMessage(claim_id=claim.id, sender_id=user.id, sender_role=user.role, body=body.body)
    db.add(m); db.flush()
    if user.role != "Customer":
        notify_customer(db, claim.customer_id, "New message on your claim", body.body[:200], "claim", claim.id)
    db.commit()
    return serialize(m)


# ---- documents ----
def validate_upload(filename, content_type, data):
    ext = os.path.splitext(filename or "")[1].lower()
    if ext not in ALLOWED_EXT:
        raise err("file_type_not_allowed", f"Extension {ext} not allowed", 422)
    if len(data) > get_settings().max_upload_mb * 1024 * 1024:
        raise err("file_too_large", "File exceeds size limit", 413)
    if EICAR in data:
        raise err("malware_detected", "Malware scan rejected this file (EICAR test signature)", 422)
    if data[:2] == b"MZ" or data[:4] == b"\x7fELF":
        raise err("executable_rejected", "Executable files are rejected", 422)
    magic = MAGIC.get(ext)
    if magic and not data.startswith(magic):
        raise err("magic_byte_mismatch", "File content does not match its extension", 422)
    allowed_mime = {"application/pdf", "text/plain", "image/jpeg", "image/png",
                    "application/vnd.openxmlformats-officedocument.wordprocessingml.document", "application/octet-stream"}
    if content_type and content_type not in allowed_mime:
        raise err("mime_not_allowed", f"MIME type {content_type} not allowed", 422)
    return ext


def extract_text(ext, data):
    if ext == ".txt":
        return data.decode("utf-8", errors="ignore")[:20000]
    if ext == ".pdf":
        try:
            import io
            from pypdf import PdfReader
            reader = PdfReader(io.BytesIO(data))
            return "\n".join((p.extract_text() or "") for p in reader.pages)[:20000]
        except Exception:
            return ""
    return ""


async def store_document(db, user, file, owner_type, owner_id, customer_id):
    data = await file.read()
    ext = validate_upload(file.filename, file.content_type, data)
    text = extract_text(ext, data)
    storage = get_settings().storage_dir
    os.makedirs(storage, exist_ok=True)
    safe = re.sub(r"[^A-Za-z0-9_.-]", "_", file.filename or "upload")
    path = os.path.join(storage, f"{secrets.token_hex(8)}-{safe}")
    with open(path, "wb") as f:
        f.write(data)
    cls = LocalDeterministicProvider().classify_document(text, file.filename or "")
    doc = models.Document(owner_type=owner_type, owner_id=owner_id, customer_id=customer_id or "",
                          filename=file.filename, content_type=file.content_type or "", size_bytes=len(data),
                          storage_path=path, classification=cls["classification"], extracted_text=text,
                          scan_status="clean", sha256=hashlib.sha256(data).hexdigest(), uploaded_by=user.email)
    db.add(doc); db.flush()
    audit(db, user, "document.uploaded", "document", doc.id, {"classification": cls["classification"]})
    return doc


@router.post("/claims/{claim_id}/documents", status_code=201)
async def upload_claim_document(claim_id: str, file: UploadFile = File(...), db: Session = Depends(get_db), user=Depends(current_user)):
    claim = get_claim(db, user, claim_id)
    doc = await store_document(db, user, file, "claim", claim.id, claim.customer_id)
    db.add(models.ClaimTimeline(claim_id=claim.id, event_type="document_uploaded",
                                description=f"Document uploaded: {doc.filename} ({doc.classification})", actor=user.email))
    db.commit()
    return serialize(doc)


@router.get("/claims/{claim_id}/documents")
def claim_documents(claim_id: str, db: Session = Depends(get_db), user=Depends(current_user)):
    claim = get_claim(db, user, claim_id)
    return {"items": [serialize(d) for d in db.query(models.Document).filter_by(owner_type="claim", owner_id=claim.id).all()]}


@router.post("/documents", status_code=201)
async def upload_document(file: UploadFile = File(...), owner_type: str = "general", owner_id: str = "",
                          db: Session = Depends(get_db), user=Depends(current_user)):
    if user.role != "Customer" and not has_permission(user, "document:upload"):
        raise err("forbidden", "Missing permission document:upload", 403)
    doc = await store_document(db, user, file, owner_type, owner_id, user.customer_id or "")
    db.commit()
    return serialize(doc)


@router.get("/documents")
def list_documents(page: int = 1, page_size: int = 20, classification: str = "",
                   db: Session = Depends(get_db), user=Depends(current_user)):
    q = db.query(models.Document)
    if user.role == "Customer":
        q = q.filter_by(customer_id=user.customer_id)
    elif not has_permission(user, "document:read"):
        raise err("forbidden", "Missing permission document:read", 403)
    if classification: q = q.filter_by(classification=classification)
    items, meta = paginate(q.order_by(models.Document.created_at.desc()), page, page_size)
    return list_response(items, meta)


@router.get("/documents/{document_id}")
def document_detail(document_id: str, db: Session = Depends(get_db), user=Depends(current_user)):
    doc = db.query(models.Document).filter_by(id=document_id).first()
    if not doc or (user.role == "Customer" and doc.customer_id != user.customer_id):
        raise err("not_found", "Document not found", 404)
    audit(db, user, "document.accessed", "document", doc.id); db.commit()
    return serialize(doc)


@router.get("/documents/{document_id}/download")
def document_download(document_id: str, db: Session = Depends(get_db), user=Depends(current_user)):
    doc = db.query(models.Document).filter_by(id=document_id).first()
    if not doc or (user.role == "Customer" and doc.customer_id != user.customer_id):
        raise err("not_found", "Document not found", 404)
    if not doc.storage_path or not os.path.exists(doc.storage_path):
        raise err("not_found", "Stored file not available (seed metadata only)", 404)
    audit(db, user, "document.downloaded", "document", doc.id); db.commit()
    return FileResponse(doc.storage_path, filename=doc.filename)


# ---- customers, communications, tasks, notifications, payments ----
@router.get("/customers")
def list_customers(page: int = 1, page_size: int = 20, q: str = "", db: Session = Depends(get_db),
                   user=Depends(require("customer:read"))):
    query = db.query(models.Customer)
    if user.role == "Customer":
        query = query.filter_by(id=user.customer_id)
    if q: query = query.filter(or_(models.Customer.full_name.ilike(f"%{q}%"), models.Customer.email.ilike(f"%{q}%")))
    items, meta = paginate(query, page, page_size)
    return list_response(items, meta)


@router.get("/customers/{customer_id}")
def customer_profile(customer_id: str, db: Session = Depends(get_db), user=Depends(require("customer:read"))):
    if user.role == "Customer" and customer_id != user.customer_id:
        raise err("not_found", "Customer not found", 404)
    c = db.query(models.Customer).filter_by(id=customer_id).first()
    if not c: raise err("not_found", "Customer not found", 404)
    out = serialize(c)
    out["policies"] = [serialize(p) for p in db.query(models.Policy).filter_by(customer_id=c.id).all()]
    out["claims"] = [serialize(x) for x in db.query(models.Claim).filter_by(customer_id=c.id).all()]
    return out


class CommIn(BaseModel):
    customer_id: str
    channel: str = "in_app"
    subject: str = ""
    body: str


@router.get("/communications/messages")
def list_comms(page: int = 1, page_size: int = 20, db: Session = Depends(get_db), user=Depends(current_user)):
    q = db.query(models.Communication)
    if user.role == "Customer": q = q.filter_by(customer_id=user.customer_id)
    elif not has_permission(user, "customer:read"): raise err("forbidden", "Forbidden", 403)
    items, meta = paginate(q.order_by(models.Communication.created_at.desc()), page, page_size)
    return list_response(items, meta)


@router.post("/communications/messages", status_code=201)
def send_comm(body: CommIn, db: Session = Depends(get_db), user=Depends(require("message:send"))):
    c = models.Communication(customer_id=body.customer_id, channel=body.channel, subject=body.subject,
                             body=body.body, direction="outbound", status="sent", sender_id=user.id)
    db.add(c); db.flush()
    notify_customer(db, body.customer_id, body.subject or "Message", body.body[:200], "communication", c.id)
    audit(db, user, "communication.sent", "communication", c.id)
    db.commit()
    return serialize(c)


class TaskIn(BaseModel):
    title: str
    description: str = ""
    assignee: str = ""
    priority: str = "normal"
    due_date: str = ""


@router.get("/tasks")
def list_tasks(page: int = 1, page_size: int = 20, status: str = "", db: Session = Depends(get_db),
               user=Depends(require("staff:read"))):
    q = db.query(models.Task)
    if status: q = q.filter_by(status=status)
    items, meta = paginate(q.order_by(models.Task.created_at.desc()), page, page_size)
    return list_response(items, meta)


@router.post("/tasks", status_code=201)
def create_task(body: TaskIn, db: Session = Depends(get_db), user=Depends(require("task:write"))):
    t = models.Task(**body.model_dump())
    db.add(t); db.flush(); db.commit()
    return serialize(t)


@router.patch("/tasks/{task_id}")
def update_task(task_id: str, body: dict, db: Session = Depends(get_db), user=Depends(require("task:write"))):
    t = db.query(models.Task).filter_by(id=task_id).first()
    if not t: raise err("not_found", "Task not found", 404)
    for k in ("status", "assignee", "priority", "title"):
        if k in body: setattr(t, k, body[k])
    db.commit()
    return serialize(t)


@router.get("/notifications")
def list_notifications(db: Session = Depends(get_db), user=Depends(current_user)):
    q = db.query(models.Notification).filter(or_(models.Notification.user_id == user.id,
                                                 models.Notification.customer_id == (user.customer_id or "__none__")))
    rows = q.order_by(models.Notification.created_at.desc()).limit(50).all()
    return {"items": [serialize(r) for r in rows]}


@router.post("/notifications/{notification_id}/read")
def read_notification(notification_id: str, db: Session = Depends(get_db), user=Depends(current_user)):
    n = db.query(models.Notification).filter_by(id=notification_id).first()
    if not n or (n.user_id not in ("", user.id) and n.customer_id != user.customer_id):
        raise err("not_found", "Notification not found", 404)
    n.is_read = True; db.commit()
    return serialize(n)


class PaymentIn(BaseModel):
    customer_id: str = ""
    policy_id: str = ""
    claim_id: str = ""
    amount: float
    direction: str = "outbound"
    method: str = "bank_transfer"


@router.get("/payments")
def list_payments(page: int = 1, page_size: int = 20, db: Session = Depends(get_db), user=Depends(current_user)):
    q = db.query(models.Payment)
    if user.role == "Customer": q = q.filter_by(customer_id=user.customer_id)
    elif not has_permission(user, "payment:read"): raise err("forbidden", "Missing permission payment:read", 403)
    items, meta = paginate(q.order_by(models.Payment.created_at.desc()), page, page_size)
    return list_response(items, meta)


@router.post("/payments", status_code=201)
def create_payment(body: PaymentIn, db: Session = Depends(get_db), user=Depends(require("payment:write"))):
    p = models.Payment(**body.model_dump(), status="pending", reference=f"PAY-{secrets.token_hex(4).upper()}")
    db.add(p); db.flush()
    audit(db, user, "payment.created", "payment", p.id, {"amount": body.amount})
    db.commit()
    return serialize(p)


@router.post("/payments/{payment_id}/complete")
def complete_payment(payment_id: str, db: Session = Depends(get_db), user=Depends(require("payment:write"))):
    p = db.query(models.Payment).filter_by(id=payment_id).first()
    if not p: raise err("not_found", "Payment not found", 404)
    p.status = "completed"
    audit(db, user, "payment.completed", "payment", p.id)
    db.commit()
    return serialize(p)


@router.get("/search")
def global_search(q: str = Query(min_length=1), db: Session = Depends(get_db), user=Depends(current_user)):
    results = {"policies": [], "claims": [], "customers": [], "documents": []}
    pq = db.query(models.Policy).filter(or_(models.Policy.policy_number.ilike(f"%{q}%"), models.Policy.product.ilike(f"%{q}%")))
    cq = db.query(models.Claim).filter(or_(models.Claim.claim_number.ilike(f"%{q}%"), models.Claim.description.ilike(f"%{q}%")))
    if user.role == "Customer":
        pq = pq.filter_by(customer_id=user.customer_id); cq = cq.filter_by(customer_id=user.customer_id)
    elif not has_permission(user, "search:use"):
        raise err("forbidden", "Missing permission search:use", 403)
    results["policies"] = [serialize(p) for p in pq.limit(10).all()]
    results["claims"] = [serialize(c) for c in cq.limit(10).all()]
    if user.role != "Customer" and has_permission(user, "customer:read"):
        results["customers"] = [serialize(c) for c in db.query(models.Customer).filter(
            or_(models.Customer.full_name.ilike(f"%{q}%"), models.Customer.email.ilike(f"%{q}%"))).limit(10).all()]
    dq = db.query(models.Document).filter(models.Document.filename.ilike(f"%{q}%"))
    if user.role == "Customer": dq = dq.filter_by(customer_id=user.customer_id)
    results["documents"] = [serialize(d) for d in dq.limit(10).all()]
    audit(db, user, "search.performed", "search", "", {"q": q}); db.commit()
    return results
