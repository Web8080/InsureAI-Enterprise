import hashlib, json, secrets, time
from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone
import jwt
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from .config import get_settings
from . import models

ph = PasswordHasher()  # Argon2id by default

ROLES = {
    "Customer": ["customer:read", "policy:read_own", "claim:create", "claim:read_own", "document:upload_own", "message:send", "ai:chat", "notification:read_own", "payment:read_own"],
    "Broker": ["customer:read", "policy:read", "claim:read", "claim:create"],
    "Claims Handler": ["staff:read", "claim:read", "claim:write", "claim:decide", "customer:read", "policy:read", "document:read", "document:upload", "message:send", "task:write", "ai:analyse", "ai:review", "ai:read", "search:use", "report:read"],
    "Claims Manager": ["staff:read", "claim:read", "claim:write", "claim:decide", "claim:approve_payment", "customer:read", "policy:read", "document:read", "document:upload", "message:send", "task:write", "ai:analyse", "ai:review", "ai:read", "search:use", "report:read", "fraud:read"],
    "Underwriter": ["staff:read", "underwriting:read", "underwriting:decide", "customer:read", "policy:read", "policy:write", "document:read", "ai:analyse", "ai:read", "search:use", "report:read"],
    "Fraud Investigator": ["staff:read", "fraud:read", "fraud:write", "claim:read", "customer:read", "policy:read", "document:read", "ai:analyse", "ai:read", "search:use", "report:read"],
    "Customer Service": ["staff:read", "customer:read", "policy:read", "claim:read", "message:send", "task:write", "document:read", "ai:chat", "ai:read", "search:use"],
    "Finance": ["staff:read", "payment:read", "payment:write", "claim:read", "policy:read", "customer:read", "report:read", "search:use"],
    "Compliance": ["staff:read", "audit:read", "governance:read", "governance:write", "claim:read", "policy:read", "customer:read", "ai:read", "report:read", "security:read", "search:use"],
    "AI Governance": ["staff:read", "governance:read", "governance:write", "ai:read", "ai:evaluate", "audit:read", "report:read", "search:use"],
    "Security": ["staff:read", "security:read", "security:write", "audit:read", "ai:read", "report:read", "search:use"],
    "Data Engineer": ["staff:read", "data:read", "data:write", "report:read", "search:use", "ai:read"],
    "Data Analyst": ["staff:read", "data:read", "report:read", "analytics:read", "search:use", "ai:read"],
    "System Administrator": ["*"],
    "Executive": ["staff:read", "report:read", "analytics:read", "governance:read", "ai:read", "audit:read", "search:use", "claim:read", "policy:read"],
    "Auditor": ["audit:read", "report:read", "governance:read", "ai:read", "security:read"],
}


def has_permission(user, perm):
    perms = ROLES.get(user.role, [])
    return "*" in perms or perm in perms


def hash_password(pw):
    return ph.hash(pw)


def verify_password(pw, hashed):
    try:
        return ph.verify(hashed, pw)
    except (VerifyMismatchError, Exception):
        return False


def make_access_token(user):
    s = get_settings()
    payload = {"sub": user.id, "email": user.email, "role": user.role, "type": "access",
               "exp": datetime.now(timezone.utc) + timedelta(minutes=s.access_minutes),
               "iat": datetime.now(timezone.utc), "jti": secrets.token_hex(8)}
    return jwt.encode(payload, s.jwt_secret, algorithm=s.jwt_algorithm)


def decode_token(token):
    s = get_settings()
    return jwt.decode(token, s.jwt_secret, algorithms=[s.jwt_algorithm])


def hash_token(token):
    return hashlib.sha256(token.encode()).hexdigest()


def audit(db, actor, action, resource_type="", resource_id="", details=None):
    last = db.query(models.AuditEvent).order_by(models.AuditEvent.seq.desc()).first()
    seq = (last.seq + 1) if last and last.seq else 1
    prev = last.hash if last else "GENESIS"
    actor_id = getattr(actor, "id", str(actor)) if actor else "system"
    actor_role = getattr(actor, "role", "") if actor else ""
    payload = {"seq": seq, "actor_id": actor_id, "action": action, "resource_type": resource_type,
               "resource_id": resource_id, "details": details or {}, "prev_hash": prev}
    h = hashlib.sha256(json.dumps(payload, sort_keys=True, default=str).encode()).hexdigest()
    ev = models.AuditEvent(seq=seq, actor_id=actor_id, actor_role=actor_role, action=action,
                           resource_type=resource_type, resource_id=str(resource_id), details=details or {},
                           prev_hash=prev, hash=h)
    db.add(ev)
    db.flush()
    return ev


def verify_chain(db):
    events = db.query(models.AuditEvent).order_by(models.AuditEvent.seq.asc()).all()
    prev = "GENESIS"
    for ev in events:
        if ev.prev_hash != prev:
            return {"valid": False, "checked": len(events), "broken_at_seq": ev.seq}
        payload = {"seq": ev.seq, "actor_id": ev.actor_id, "action": ev.action, "resource_type": ev.resource_type,
                   "resource_id": ev.resource_id, "details": ev.details or {}, "prev_hash": ev.prev_hash}
        h = hashlib.sha256(json.dumps(payload, sort_keys=True, default=str).encode()).hexdigest()
        if h != ev.hash:
            return {"valid": False, "checked": len(events), "broken_at_seq": ev.seq}
        prev = ev.hash
    return {"valid": True, "checked": len(events), "broken_at_seq": None}


class RateLimiter:
    """In-process limiter. Set REDIS_URL in production and swap backend; interface stays."""
    def __init__(self, limit=120, window=60):
        self.limit, self.window, self.hits = limit, window, defaultdict(deque)

    def allow(self, key):
        now = time.time()
        q = self.hits[key]
        while q and q[0] < now - self.window:
            q.popleft()
        if len(q) >= self.limit:
            return False
        q.append(now)
        return True


limiter = RateLimiter()
login_limiter = RateLimiter(limit=20, window=300)
