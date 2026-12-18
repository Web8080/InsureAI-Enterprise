from fastapi import Depends, HTTPException, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session
import jwt as pyjwt
from .db import get_db
from . import models
from .security import decode_token, has_permission

bearer = HTTPBearer(auto_error=False)


def err(code, message, status=400, details=None):
    return HTTPException(status_code=status, detail={"error": {"code": code, "message": message, "details": details or {}}})


def current_user(creds: HTTPAuthorizationCredentials = Depends(bearer), db: Session = Depends(get_db)):
    if not creds:
        raise err("unauthenticated", "Authentication required", 401)
    try:
        payload = decode_token(creds.credentials)
    except pyjwt.ExpiredSignatureError:
        raise err("token_expired", "Access token expired", 401)
    except Exception:
        raise err("invalid_token", "Invalid access token", 401)
    if payload.get("type") != "access":
        raise err("invalid_token", "Invalid token type", 401)
    user = db.query(models.User).filter_by(id=payload["sub"]).first()
    if not user or not user.is_active:
        raise err("unauthenticated", "User not found or inactive", 401)
    return user


def require(perm):
    def dep(user=Depends(current_user)):
        if not has_permission(user, perm):
            raise err("forbidden", f"Missing permission {perm}", 403)
        return user
    return dep


def paginate(q, page=1, page_size=20):
    page = max(1, page); page_size = min(100, max(1, page_size))
    total = q.count()
    items = q.offset((page - 1) * page_size).limit(page_size).all()
    return items, {"page": page, "page_size": page_size, "total": total}


def serialize(obj, fields=None):
    if obj is None:
        return None
    cols = fields or [c.name for c in obj.__table__.columns]
    out = {}
    for c in cols:
        v = getattr(obj, c, None)
        if hasattr(v, "isoformat"):
            v = v.isoformat()
        out[c] = v
    return out


def list_response(items, meta, fields=None):
    return {"items": [serialize(i, fields) for i in items], **meta}
