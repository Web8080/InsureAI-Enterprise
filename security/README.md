# Security

- Auth: Argon2id passwords, JWT access tokens, refresh rotation with reuse detection and
  family revocation, TOTP MFA, account lockout, suspicious-login security events.
- Authorisation: permission matrix per role on every sensitive endpoint, ABAC so customers
  only ever see their own records (IDOR returns 404, no existence leak).
- Audit: append-only hash-chained `audit_events`, verify at `GET /api/v1/audit/verify`.
- Uploads: extension, MIME, magic-byte and size validation, EICAR signature and executable
  header rejection, local object storage.
- AI security (`backend/app/ai_gateway/security_ai.py`): prompt injection detection
  (including indirect via documents), DLP checks, output schema validation, excessive
  agency limits (max tool calls, loop detection), security events recorded.
- Rate limiting in-process (Redis optional via `REDIS_URL`, interface unchanged).
- API keys stored hashed, shown once. No secrets in code. Synthetic data only.
