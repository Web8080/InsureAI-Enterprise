# InsureAI Enterprise Backend

Enterprise insurance operating system for a single organisation (not multi-tenant).
Customer portal plus staff operations: policies, claims FNOL workflow, underwriting,
fraud/risk signals, documents, communications, tasks, payments, AI agents with human
approval, RAG with citations, AI governance and security, RBAC plus ABAC, hash-chained
audit. AI recommends, a human decides. Fraud language is always probabilistic.
All seeded data is synthetic and labelled as such.

## Run

```bash
cd backend
python3.12 -m venv ../.venv && ../.venv/bin/pip install -r requirements.txt
../.venv/bin/uvicorn app.main:app --port 8000
```

Runs with zero external services and no API keys: SQLite fallback, local deterministic AI
provider, local object storage. Health: `GET /health`, `GET /health/ready`. OpenAPI UI at
`/docs`. API prefix `/api/v1`. CORS allows `http://localhost:3000`.

Production: set `DATABASE_URL` to PostgreSQL (pgvector-ready embedding interface, JSON
embeddings locally), `JWT_SECRET`, `ENVIRONMENT=production`, optionally `REDIS_URL`.
Migrations: `alembic upgrade head` (initial migration creates all tables from the same
SQLAlchemy metadata as the SQLite `create_all` fallback, so both stay consistent).

## Seed users

Seeded on startup when the database is empty (`SEED_DEMO_DATA=true` default). Password for
all: value of `SEED_PASSWORD`, default `ChangeMe123!`. Change before any real deployment.

| Email | Role |
|---|---|
| customer@example.test | Customer |
| claims@example.test | Claims Handler |
| manager@example.test | Claims Manager |
| underwriter@example.test | Underwriter |
| fraud@example.test | Fraud Investigator |
| service@example.test | Customer Service |
| finance@example.test | Finance |
| compliance@example.test | Compliance |
| governance@example.test | AI Governance |
| security@example.test | Security |
| data@example.test | Data Engineer |
| analyst@example.test | Data Analyst |
| admin@example.test | System Administrator |
| executive@example.test | Executive |
| auditor@example.test | Auditor |

Seed also creates synthetic customers, policies across motor/home/life/health/travel,
claims in various states, underwriting applications, fraud alerts, document metadata,
communications, tasks, payments, AI systems inventory, prompts, models, policy-wording
knowledge documents for RAG, and warehouse metrics.

## Layout decision

AI, RAG, agents, governance, security and evaluation code lives as packages under
`backend/app/` (`ai_gateway`, `agents`, `rag`, `evaluation`) so the backend imports one
clean package with no duplication. The top-level `ai/`, `rag/`, `agents/`, `governance/`,
`security/` and `evaluation/` directories hold READMEs, re-export shims, the golden
evaluation dataset, fine-tuning dataset preparation plus baseline, and the benchmarking
harness. See each top-level README.

## Key behaviours

- Auth: register with email verification token (dev-mode field labelled dev only), login
  with MFA challenge, refresh rotation with reuse detection, logout, TOTP MFA setup/verify,
  password reset, sessions list/revoke, lockout after 5 failures, suspicious-login events.
- Errors: consistent shape `{error: {code, message, details}}`. Invalid claim transitions
  return 409. Claim state machine: draft, submitted, triaged, under_review,
  evidence_required, investigation, decision (approved/partially_approved/rejected),
  settlement, closed, plus reopened and appeal.
- Outbox events (ClaimCreated and others) processed by an in-process worker that creates
  tasks and notifications.
- AI gateway: routing by task/complexity/sensitivity/cost/latency, versioned prompt
  registry, context engineering with token budget trace, safety checks, cost accounting
  (local provider cost 0, labelled), full run tracing. Remote providers are stubs behind
  env keys that raise clear not-configured errors, never fake responses.
- High-risk agent tools create human approval items instead of executing.

## Tests

```bash
../.venv/bin/python -m pytest ../tests -q
```

Unit, integration, security and a full demo-scenario end-to-end test.

## Honest limitations

- Local AI provider is rule-based and extractive, not a language model. Remote providers
  are documented stubs, not live integrations.
- Embeddings are deterministic hashing embeddings; quality is below a trained embedding
  model. Postgres deployments should move chunk embeddings to pgvector.
- Malware scanning is local signature and header checks (EICAR, executable headers), not
  a full antivirus engine. OCR is text-layer extraction for txt/pdf only.
- Rate limiting is in-process; Redis is optional via env but the limiter backend swap is
  not wired. Object storage is a local directory.
- LoRA/QLoRA training is guarded and does not run without a GPU and ML dependencies; no
  fine-tuned model is claimed. Dataset preparation and baseline metrics are real.
- Data platform read APIs return whatever the pipeline tables hold, empty honestly.
