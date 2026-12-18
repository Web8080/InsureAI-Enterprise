import secrets
from datetime import datetime, timedelta, timezone
import pyotp
from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel, Field
EmailStr = str  # .test seed domains are rejected by strict email validators
from sqlalchemy.orm import Session
from .. import models
from ..config import get_settings
from ..db import get_db
from ..deps import current_user, err, serialize
from ..security import audit, hash_password, hash_token, login_limiter, make_access_token, verify_password

router = APIRouter(prefix="/auth", tags=["auth"])


class RegisterIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    full_name: str = ""


class LoginIn(BaseModel):
    email: EmailStr
    password: str
    mfa_code: str = ""


class RefreshIn(BaseModel):
    refresh_token: str


class VerifyIn(BaseModel):
    token: str


class ResetRequestIn(BaseModel):
    email: EmailStr


class ResetConfirmIn(BaseModel):
    token: str
    new_password: str = Field(min_length=8)


class MfaVerifyIn(BaseModel):
    code: str


def user_out(u):
    return {"id": u.id, "email": u.email, "full_name": u.full_name, "role": u.role,
            "customer_id": u.customer_id, "email_verified": u.email_verified, "mfa_enabled": u.mfa_enabled}


def issue_tokens(db, user, request=None, family_id=None):
    refresh = secrets.token_urlsafe(48)
    sess = models.Session(user_id=user.id, refresh_hash=hash_token(refresh),
                          family_id=family_id or secrets.token_hex(16),
                          user_agent=request.headers.get("user-agent", "") if request else "",
                          ip=request.client.host if request and request.client else "",
                          expires_at=datetime.now(timezone.utc) + timedelta(days=get_settings().refresh_days))
    db.add(sess); db.flush()
    return {"access_token": make_access_token(user), "refresh_token": refresh, "token_type": "bearer",
            "session_id": sess.id, "user": user_out(user)}


@router.post("/register", status_code=201)
def register(body: RegisterIn, db: Session = Depends(get_db)):
    if db.query(models.User).filter_by(email=body.email.lower()).first():
        raise err("email_taken", "Email already registered", 409)
    cust = models.Customer(full_name=body.full_name or body.email, email=body.email.lower(), synthetic=False)
    db.add(cust); db.flush()
    token = secrets.token_urlsafe(32)
    user = models.User(email=body.email.lower(), password_hash=hash_password(body.password),
                       full_name=body.full_name, role="Customer", customer_id=cust.id, verification_token=token)
    db.add(user); db.flush()
    audit(db, user, "auth.register", "user", user.id)
    db.commit()
    out = {"user": user_out(user), "message": "Registered. Verify your email to activate fully."}
    if get_settings().environment != "production":
        out["dev_verification_token"] = token
        out["dev_note"] = "Development only field. In production this token is emailed."
    return out


@router.post("/verify-email")
def verify_email(body: VerifyIn, db: Session = Depends(get_db)):
    user = db.query(models.User).filter_by(verification_token=body.token).first()
    if not user:
        raise err("invalid_token", "Verification token invalid", 400)
    user.email_verified = True
    user.verification_token = None
    audit(db, user, "auth.verify_email", "user", user.id)
    db.commit()
    return {"verified": True}


@router.post("/login")
def login(body: LoginIn, request: Request, db: Session = Depends(get_db)):
    if not login_limiter.allow(body.email.lower()):
        raise err("rate_limited", "Too many login attempts", 429)
    user = db.query(models.User).filter_by(email=body.email.lower()).first()
    now = datetime.now(timezone.utc)
    if user and user.locked_until and user.locked_until.replace(tzinfo=timezone.utc) > now:
        raise err("account_locked", "Account temporarily locked after repeated failures", 423)
    if not user or not verify_password(body.password, user.password_hash):
        if user:
            user.failed_logins = (user.failed_logins or 0) + 1
            if user.failed_logins >= 5:
                user.locked_until = now + timedelta(minutes=15)
                db.add(models.SecurityEvent(event_type="account_lockout", severity="high", actor_id=user.id,
                                            details={"failed_logins": user.failed_logins}))
            if user.failed_logins >= 3:
                db.add(models.SecurityEvent(event_type="suspicious_login", severity="medium", actor_id=user.id,
                                            details={"failed_logins": user.failed_logins}))
                audit(db, user, "auth.suspicious_login", "user", user.id, {"failed": user.failed_logins})
            db.commit()
        raise err("invalid_credentials", "Invalid email or password", 401)
    if user.mfa_enabled:
        if not body.mfa_code:
            return {"mfa_required": True, "message": "Enter your authenticator code"}
        if not pyotp.TOTP(user.mfa_secret).verify(body.mfa_code, valid_window=1):
            raise err("invalid_mfa", "Invalid MFA code", 401)
    user.failed_logins = 0
    user.locked_until = None
    out = issue_tokens(db, user, request)
    audit(db, user, "auth.login", "user", user.id)
    db.commit()
    return out


@router.post("/refresh")
def refresh(body: RefreshIn, request: Request, db: Session = Depends(get_db)):
    sess = db.query(models.Session).filter_by(refresh_hash=hash_token(body.refresh_token)).first()
    if not sess:
        raise err("invalid_token", "Refresh token invalid", 401)
    if sess.revoked:
        # reuse detection: revoke whole family
        db.query(models.Session).filter_by(family_id=sess.family_id).update({"revoked": True})
        db.add(models.SecurityEvent(event_type="refresh_token_reuse", severity="critical", actor_id=sess.user_id,
                                    details={"family_id": sess.family_id}))
        audit(db, sess.user_id, "auth.refresh_reuse_detected", "session", sess.id)
        db.commit()
        raise err("token_reuse", "Refresh token reuse detected, all sessions revoked", 401)
    if sess.expires_at and sess.expires_at.replace(tzinfo=timezone.utc) < datetime.now(timezone.utc):
        raise err("token_expired", "Refresh token expired", 401)
    user = db.query(models.User).filter_by(id=sess.user_id).first()
    sess.revoked = True
    out = issue_tokens(db, user, request, family_id=sess.family_id)
    audit(db, user, "auth.refresh", "session", sess.id)
    db.commit()
    return out


@router.post("/logout")
def logout(body: RefreshIn, db: Session = Depends(get_db), user=Depends(current_user)):
    sess = db.query(models.Session).filter_by(refresh_hash=hash_token(body.refresh_token), user_id=user.id).first()
    if sess:
        sess.revoked = True
    audit(db, user, "auth.logout", "user", user.id)
    db.commit()
    return {"logged_out": True}


@router.get("/me")
def me(user=Depends(current_user)):
    return user_out(user)


@router.get("/sessions")
def sessions(db: Session = Depends(get_db), user=Depends(current_user)):
    rows = db.query(models.Session).filter_by(user_id=user.id).order_by(models.Session.created_at.desc()).all()
    return {"items": [serialize(r, ["id", "user_agent", "ip", "revoked", "expires_at", "created_at"]) for r in rows]}


@router.delete("/sessions/{session_id}")
def delete_session(session_id: str, db: Session = Depends(get_db), user=Depends(current_user)):
    sess = db.query(models.Session).filter_by(id=session_id, user_id=user.id).first()
    if not sess:
        raise err("not_found", "Session not found", 404)
    sess.revoked = True
    audit(db, user, "auth.session_revoked", "session", sess.id)
    db.commit()
    return {"revoked": True}


@router.post("/mfa/setup")
def mfa_setup(db: Session = Depends(get_db), user=Depends(current_user)):
    secret = pyotp.random_base32()
    user.mfa_secret = secret
    db.commit()
    return {"secret": secret, "otpauth_uri": pyotp.TOTP(secret).provisioning_uri(name=user.email, issuer_name="InsureAI"),
            "note": "Confirm with POST /auth/mfa/verify"}


@router.post("/mfa/verify")
def mfa_verify(body: MfaVerifyIn, db: Session = Depends(get_db), user=Depends(current_user)):
    if not user.mfa_secret or not pyotp.TOTP(user.mfa_secret).verify(body.code, valid_window=1):
        raise err("invalid_mfa", "Invalid MFA code", 401)
    user.mfa_enabled = True
    audit(db, user, "auth.mfa_enabled", "user", user.id)
    db.commit()
    return {"mfa_enabled": True}


@router.post("/password-reset/request")
def reset_request(body: ResetRequestIn, db: Session = Depends(get_db)):
    user = db.query(models.User).filter_by(email=body.email.lower()).first()
    out = {"message": "If that email exists, a reset link has been sent"}
    if user:
        token = secrets.token_urlsafe(32)
        user.reset_token = token
        user.reset_expires = datetime.now(timezone.utc) + timedelta(hours=1)
        audit(db, user, "auth.password_reset_requested", "user", user.id)
        db.commit()
        if get_settings().environment != "production":
            out["dev_reset_token"] = token
    return out


@router.post("/password-reset/confirm")
def reset_confirm(body: ResetConfirmIn, db: Session = Depends(get_db)):
    user = db.query(models.User).filter_by(reset_token=body.token).first()
    if not user or (user.reset_expires and user.reset_expires.replace(tzinfo=timezone.utc) < datetime.now(timezone.utc)):
        raise err("invalid_token", "Reset token invalid or expired", 400)
    user.password_hash = hash_password(body.new_password)
    user.reset_token = None
    db.query(models.Session).filter_by(user_id=user.id).update({"revoked": True})
    audit(db, user, "auth.password_reset", "user", user.id)
    db.commit()
    return {"reset": True}
