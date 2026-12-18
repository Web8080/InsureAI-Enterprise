import hashlib, secrets
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from .. import models
from ..db import get_db
from ..deps import current_user, err, list_response, paginate, require, serialize
from ..security import ROLES, audit, hash_password, verify_chain
from ..services import refresh_warehouse

router = APIRouter(tags=["admin-governance"])


def generic_list(db, model, page, page_size, filters=None):
    q = db.query(model)
    for k, v in (filters or {}).items():
        if v: q = q.filter(getattr(model, k) == v)
    items, meta = paginate(q.order_by(model.created_at.desc()), page, page_size)
    return list_response(items, meta)


# audit
@router.get("/audit/events")
def audit_events(page: int = 1, page_size: int = 20, action: str = "", actor_id: str = "",
                 db: Session = Depends(get_db), user=Depends(require("audit:read"))):
    q = db.query(models.AuditEvent)
    if action: q = q.filter(models.AuditEvent.action.ilike(f"%{action}%"))
    if actor_id: q = q.filter_by(actor_id=actor_id)
    items, meta = paginate(q.order_by(models.AuditEvent.seq.desc()), page, page_size)
    return list_response(items, meta)


@router.get("/audit/verify")
def audit_verify(db: Session = Depends(get_db), user=Depends(require("audit:read"))):
    return verify_chain(db)


# admin
@router.get("/admin/users")
def admin_users(page: int = 1, page_size: int = 20, role: str = "", db: Session = Depends(get_db),
                user=Depends(require("admin:users")) if False else Depends(current_user)):
    if user.role != "System Administrator":
        raise err("forbidden", "System Administrator only", 403)
    q = db.query(models.User)
    if role: q = q.filter_by(role=role)
    items, meta = paginate(q, page, page_size)
    return {"items": [{k: v for k, v in serialize(i).items() if k not in ("password_hash", "mfa_secret", "reset_token", "verification_token")} for i in items], **meta}


class AdminUserIn(BaseModel):
    email: str
    password: str
    full_name: str = ""
    role: str = "Customer"


def require_admin(user):
    if user.role != "System Administrator":
        raise err("forbidden", "System Administrator only", 403)


@router.post("/admin/users", status_code=201)
def admin_create_user(body: AdminUserIn, db: Session = Depends(get_db), user=Depends(current_user)):
    require_admin(user)
    if body.role not in ROLES:
        raise err("validation", f"Unknown role {body.role}", 422)
    if db.query(models.User).filter_by(email=body.email.lower()).first():
        raise err("email_taken", "Email already registered", 409)
    u = models.User(email=body.email.lower(), password_hash=hash_password(body.password),
                    full_name=body.full_name, role=body.role, email_verified=True)
    db.add(u); db.flush()
    audit(db, user, "admin.user_created", "user", u.id, {"role": body.role})
    db.commit()
    return {"id": u.id, "email": u.email, "role": u.role, "full_name": u.full_name}


@router.patch("/admin/users/{user_id}")
def admin_update_user(user_id: str, body: dict, db: Session = Depends(get_db), user=Depends(current_user)):
    require_admin(user)
    u = db.query(models.User).filter_by(id=user_id).first()
    if not u: raise err("not_found", "User not found", 404)
    for k in ("role", "is_active", "full_name"):
        if k in body: setattr(u, k, body[k])
    audit(db, user, "admin.user_updated", "user", u.id, body)
    db.commit()
    return {"id": u.id, "email": u.email, "role": u.role, "is_active": u.is_active}


@router.get("/admin/roles")
def admin_roles(db: Session = Depends(get_db), user=Depends(current_user)):
    if user.role not in ("System Administrator", "Compliance", "Auditor", "AI Governance"):
        raise err("forbidden", "Forbidden", 403)
    return {"items": [{"name": name, "permissions": perms} for name, perms in ROLES.items()]}


@router.get("/admin/config")
def admin_config(db: Session = Depends(get_db), user=Depends(current_user)):
    require_admin(user)
    return {"items": [serialize(r) for r in db.query(models.ConfigItem).all()]}


@router.put("/admin/config/{key}")
def admin_set_config(key: str, body: dict, db: Session = Depends(get_db), user=Depends(current_user)):
    require_admin(user)
    item = db.query(models.ConfigItem).filter_by(key=key).first()
    if not item:
        item = models.ConfigItem(key=key); db.add(item)
    item.value = body.get("value", body)
    db.flush()
    audit(db, user, "admin.config_changed", "config", key, {"value": item.value})
    db.commit()
    return serialize(item)


@router.get("/admin/feature-flags")
def feature_flags(db: Session = Depends(get_db), user=Depends(current_user)):
    return {"items": [serialize(r) for r in db.query(models.FeatureFlag).all()]}


@router.put("/admin/feature-flags/{key}")
def set_flag(key: str, body: dict, db: Session = Depends(get_db), user=Depends(current_user)):
    require_admin(user)
    flag = db.query(models.FeatureFlag).filter_by(key=key).first()
    if not flag:
        flag = models.FeatureFlag(key=key); db.add(flag)
    flag.enabled = bool(body.get("enabled", False))
    db.flush()
    audit(db, user, "admin.feature_flag_changed", "feature_flag", key, {"enabled": flag.enabled})
    db.commit()
    return serialize(flag)


class ApiKeyIn(BaseModel):
    name: str
    scopes: list = []


@router.get("/admin/api-keys")
def list_api_keys(db: Session = Depends(get_db), user=Depends(current_user)):
    require_admin(user)
    return {"items": [serialize(r, ["id", "name", "prefix", "scopes", "revoked", "created_by", "created_at"])
                      for r in db.query(models.ApiKey).all()]}


@router.post("/admin/api-keys", status_code=201)
def create_api_key(body: ApiKeyIn, db: Session = Depends(get_db), user=Depends(current_user)):
    require_admin(user)
    raw = "insureai_" + secrets.token_urlsafe(32)
    key = models.ApiKey(name=body.name, key_hash=hashlib.sha256(raw.encode()).hexdigest(),
                        prefix=raw[:16], scopes=body.scopes, created_by=user.email)
    db.add(key); db.flush()
    audit(db, user, "admin.api_key_created", "api_key", key.id, {"name": body.name})
    db.commit()
    return {"id": key.id, "name": key.name, "api_key": raw, "note": "Shown once. Only the hash is stored."}


@router.delete("/admin/api-keys/{key_id}")
def revoke_api_key(key_id: str, db: Session = Depends(get_db), user=Depends(current_user)):
    require_admin(user)
    key = db.query(models.ApiKey).filter_by(id=key_id).first()
    if not key: raise err("not_found", "API key not found", 404)
    key.revoked = True
    audit(db, user, "admin.api_key_revoked", "api_key", key.id)
    db.commit()
    return {"revoked": True}


# governance
class AISystemIn(BaseModel):
    name: str
    purpose: str = ""
    owner: str = ""
    risk_tier: str = "medium"
    data_used: list = []
    human_oversight: str = ""


@router.get("/governance/ai-systems")
def gov_systems(page: int = 1, page_size: int = 20, db: Session = Depends(get_db), user=Depends(require("governance:read"))):
    return generic_list(db, models.AISystem, page, page_size)


@router.post("/governance/ai-systems", status_code=201)
def gov_create_system(body: AISystemIn, db: Session = Depends(get_db), user=Depends(require("governance:write"))):
    s = models.AISystem(**body.model_dump())
    db.add(s); db.flush()
    audit(db, user, "governance.ai_system_created", "ai_system", s.id)
    db.commit()
    return serialize(s)


@router.get("/governance/ai-systems/{system_id}")
def gov_system_detail(system_id: str, db: Session = Depends(get_db), user=Depends(require("governance:read"))):
    s = db.query(models.AISystem).filter_by(id=system_id).first()
    if not s: raise err("not_found", "AI system not found", 404)
    return serialize(s)


class RiskIn(BaseModel):
    ai_system_id: str = ""
    title: str
    likelihood: int = 3
    impact: int = 3
    mitigations: str = ""


@router.get("/governance/risk-assessments")
def gov_risks(page: int = 1, page_size: int = 20, db: Session = Depends(get_db), user=Depends(require("governance:read"))):
    return generic_list(db, models.RiskAssessment, page, page_size)


@router.post("/governance/risk-assessments", status_code=201)
def gov_create_risk(body: RiskIn, db: Session = Depends(get_db), user=Depends(require("governance:write"))):
    r = models.RiskAssessment(**body.model_dump())
    db.add(r); db.flush(); db.commit()
    return serialize(r)


class IncidentIn(BaseModel):
    title: str
    severity: str = "medium"
    description: str = ""
    ai_system_id: str = ""


@router.get("/governance/incidents")
def gov_incidents(page: int = 1, page_size: int = 20, db: Session = Depends(get_db), user=Depends(require("governance:read"))):
    return generic_list(db, models.GovernanceIncident, page, page_size)


@router.post("/governance/incidents", status_code=201)
def gov_create_incident(body: IncidentIn, db: Session = Depends(get_db), user=Depends(require("governance:write"))):
    i = models.GovernanceIncident(**body.model_dump())
    db.add(i); db.flush()
    audit(db, user, "governance.incident_created", "incident", i.id)
    db.commit()
    return serialize(i)


@router.get("/governance/approvals")
def gov_approvals(page: int = 1, page_size: int = 20, status: str = "", db: Session = Depends(get_db),
                  user=Depends(require("governance:read"))):
    return generic_list(db, models.Approval, page, page_size, {"status": status})


# security
@router.get("/security/events")
def security_events(page: int = 1, page_size: int = 20, event_type: str = "", db: Session = Depends(get_db),
                    user=Depends(require("security:read"))):
    return generic_list(db, models.SecurityEvent, page, page_size, {"event_type": event_type})


@router.patch("/security/events/{event_id}")
def security_event_update(event_id: str, body: dict, db: Session = Depends(get_db), user=Depends(require("security:write"))):
    e = db.query(models.SecurityEvent).filter_by(id=event_id).first()
    if not e: raise err("not_found", "Event not found", 404)
    if "status" in body: e.status = body["status"]
    audit(db, user, "security.event_updated", "security_event", e.id, body)
    db.commit()
    return serialize(e)


# data platform read APIs (honest empty if pipeline has not written)
@router.get("/data/pipelines")
def data_pipelines(page: int = 1, page_size: int = 20, db: Session = Depends(get_db), user=Depends(require("data:read"))):
    return generic_list(db, models.PipelineRun, page, page_size)


@router.post("/data/pipelines/refresh")
def data_refresh(db: Session = Depends(get_db), user=Depends(require("data:write"))):
    out = refresh_warehouse(db)
    audit(db, user, "data.warehouse_refreshed", "pipeline", "", out)
    db.commit()
    return out


@router.get("/data/quality")
def data_quality(page: int = 1, page_size: int = 20, db: Session = Depends(get_db), user=Depends(require("data:read"))):
    return generic_list(db, models.DataQualityResult, page, page_size)


@router.get("/data/lineage")
def data_lineage(page: int = 1, page_size: int = 20, db: Session = Depends(get_db), user=Depends(require("data:read"))):
    return generic_list(db, models.LineageEntry, page, page_size)


@router.get("/data/catalog")
def data_catalog(page: int = 1, page_size: int = 20, db: Session = Depends(get_db), user=Depends(require("data:read"))):
    return generic_list(db, models.CatalogEntry, page, page_size)
