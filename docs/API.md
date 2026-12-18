# API

Base URL: backend on port 8000, API under `/api/v1`. The frontend reaches
it through `NEXT_PUBLIC_API_URL`. Interactive OpenAPI documentation is
served by FastAPI at `/docs` on the backend origin in development.

## Authentication and authorisation

- `POST /api/v1/auth/login` exchanges credentials for a JWT access token.
- Send `Authorization: Bearer <token>` on every other request.
- Tokens carry the user ID and role. Roles: customer, claims_handler,
  underwriter, support, admin, auditor. Endpoints declare the roles they
  accept; object-level checks ensure customers only ever see their own
  policies, claims and documents.
- Seed users exist only when `SEED_DEMO_DATA=true` (local development),
  use `example.test` addresses and the `SEED_PASSWORD` value.

## Domains

| Domain | Representative routes | Notes |
|---|---|---|
| Health | `GET /health` | Unauthenticated, used by compose, ECS and k8s probes |
| Auth | `POST /api/v1/auth/login`, `GET /api/v1/auth/me` | JWT issue and identity |
| Customers | `GET/POST /api/v1/customers`, `GET/PATCH /api/v1/customers/{id}` | Staff manage, customers read own record |
| Policies | `GET/POST /api/v1/policies`, `GET /api/v1/policies/{id}` | Quote and bind flow, status lifecycle |
| Claims / FNOL | `POST /api/v1/claims`, `GET /api/v1/claims`, `GET/PATCH /api/v1/claims/{id}`, `POST /api/v1/claims/{id}/decision` | Decision endpoint records the human decider |
| Documents | `POST /api/v1/documents`, `GET /api/v1/documents/{id}`, download route | Metadata plus SHA-256, malware-scan status, audited download |
| Underwriting | `GET /api/v1/underwriting/queue`, `POST /api/v1/underwriting/{id}/decision` | Referrals and decisions with risk score |
| Fraud | `GET /api/v1/fraud/alerts`, `PATCH /api/v1/fraud/alerts/{id}` | Alerts are signals, disposition by staff |
| AI agents | `GET/POST /api/v1/agents`, `POST /api/v1/agents/{id}/run`, `GET /api/v1/ai-runs`, `POST /api/v1/ai-runs/{id}/review` | Registry, runs, human review |
| Communications | `GET /api/v1/communications`, `POST /api/v1/communications` | Recorded always, sent only when a provider is configured |
| Audit | `GET /api/v1/audit-events` | Auditor and admin only |
| Analytics | `GET /api/v1/analytics/...` | Aggregates mirroring warehouse analytics models |

Route shapes above are the contract the frontend and tests build against.
The authoritative, always-current reference is the generated OpenAPI
schema from the running backend.

## Conventions

- JSON in and out. Timestamps UTC ISO 8601. Money in GBP as numbers with
  two decimal places. IDs are strings such as `CLM-000001` in data
  exports; API resource IDs follow the backend model.
- Lists support `limit` and `offset` pagination and return a total count.
  Filters are explicit query parameters per endpoint, never free-form SQL
  or field selection.
- Sorting is by creation time descending unless an endpoint documents
  otherwise.

## Errors

Errors use one shape everywhere:

```json
{
  "error": {
    "code": "claim_not_found",
    "message": "Claim CLM-000001 was not found.",
    "details": {}
  }
}
```

| Status | Meaning |
|---|---|
| 400 | Malformed request |
| 401 | Missing or invalid token |
| 403 | Authenticated but not authorised for this record or action |
| 404 | Resource not found, also used to avoid leaking other customers' records |
| 409 | Conflict, for example a decision on an already-decided claim |
| 422 | Validation failed, field details in `details` |
| 500 | Unexpected error, correlation ID in logs, no stack trace to clients |

## Idempotency

Consequential POSTs (claim submission, decision recording, payment
instruction, AI run creation) accept an `Idempotency-Key` header. Replaying
the same key with the same body returns the original response instead of
creating a duplicate; the same key with a different body returns 409.
Clients generating keys should use a UUID per user intent, not per retry.

## Versioning

Breaking changes go under a new `/api/v2` prefix. Additive fields within
v1 are allowed; clients must ignore unknown fields. Deprecations are
announced in release notes with a removal window, never silent.
