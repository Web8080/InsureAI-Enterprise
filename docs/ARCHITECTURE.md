# Architecture

InsureAI Enterprise is an operating system for a single insurance
organisation: customer portal, claims and FNOL, underwriting, fraud and
risk signals, AI agents with retrieval, data engineering with a Snowflake
warehouse design, AI governance and security, RBAC and audit, across the
full software delivery lifecycle. It is not multi-tenant SaaS. One insurer,
one deployment, one data boundary. The governing product rule is that AI
recommends and humans decide on consequential actions: claim decisions,
underwriting decisions, payments and customer communications with legal or
financial effect all require an accountable human decision recorded in the
system.

## System diagram

```text
                         +----------------------+
   Customers / staff --->|  Next.js frontend    |  port 3000
                         |  (customer portal +  |
                         |   staff console)     |
                         +----------+-----------+
                                    | HTTPS, /api/v1, JWT
                         +----------v-----------+
                         |  FastAPI backend     |  port 8000
                         |  auth + RBAC, claims,|
                         |  underwriting, fraud,|
                         |  documents, audit    |
                         +--+-------+-------+---+
                            |       |       |
              +-------------v+  +---v----+  +v---------------------+
              | PostgreSQL   |  | Redis  |  | Object storage       |
              | + pgvector   |  | cache/ |  | documents (S3/MinIO, |
              | (SQLite for  |  | queues |  | local FS fallback)   |
              |  bare local) |  +--------+  +----------------------+
              +------+-------+
                     | operational data
              +------v-------------------------------------------+
              | Data engineering pipeline (data-engineering/)    |
              | RAW -> STAGING -> CLEAN -> CURATED -> ANALYTICS  |
              | local SQLite warehouse mirrors Snowflake layers  |
              +------+-------------------------------------------+
                     | when an account exists (env credentials)
              +------v----------------+
              | Snowflake warehouse   |  snowflake/ DDL + loads
              +-----------------------+

   AI layer (inside/adjacent to backend):
   local deterministic provider by default, no API key, cost 0.
   Agent registry, policy checks, human review queue, evaluation harness.
   Hosted model providers, email, SMS and malware scanning are documented
   integration boundaries with working local implementations, never faked
   connections.
```

## Service boundaries

| Component | Owns | Does not own |
|---|---|---|
| Frontend (`frontend/`) | Customer portal and staff console UI, calls `/api/v1` only | Business rules, direct database access |
| Backend (`backend/`) | API, auth and RBAC, claims, underwriting, fraud workflow, documents metadata, audit trail, seed data | Warehouse analytics, model training |
| AI / agents (`ai/`, `agents/`, `rag/`) | Provider abstraction, agent registry and runs, retrieval over policy documents | Final decisions on claims or underwriting |
| Governance (`governance/`, `security/`) | AI policy, human review, evaluation gates, security controls | Product features |
| Data (`data/`) | Synthetic data generation, data dictionary | Real customer data, ever |
| Data engineering (`data-engineering/`) | ETL, cleaning, quality, DLQ, lineage, local warehouse, analytics models | Operational writes back to the backend |
| Snowflake (`snowflake/`) | Warehouse DDL, loads, masking, roles for a real account | Any live connection from this repo |
| Infra (`docker/`, `terraform/`, `infra/`, `scripts/`) | Compose stack, AWS IaC, Kubernetes manifests, dev scripts | Application code |

## Contracts between components

- Frontend to backend: REST under `/api/v1`, JWT bearer auth,
  `NEXT_PUBLIC_API_URL` tells the browser bundle where the API lives.
  Health at `GET /health` on port 8000.
- Backend to database: `DATABASE_URL`. Postgres with pgvector in compose
  and production; SQLite fallback for a bare local run so the platform
  starts with zero infrastructure.
- Backend to Redis: `REDIS_URL`, cache and background queues.
- Backend to storage: `STORAGE_BACKEND=local` filesystem fallback, or
  `s3` against MinIO locally and AWS S3 in production.
- Backend to AI: `AI_PROVIDER=local` deterministic provider. Every AI run
  is recorded (task, provider, model, tokens, latency, cost, human
  decision) so governance and analytics read the same truth.
- Pipeline to warehouse: layered tables RAW, STAGING, CLEAN, CURATED,
  ANALYTICS, locally as SQLite table prefixes, in Snowflake as schemas.
- Seed contract: demo users on `example.test` addresses, password from
  `SEED_PASSWORD` (local default `ChangeMe123!`), `SEED_DEMO_DATA` toggles
  seeding. Synthetic data is labelled `is_synthetic` end to end.

## The eight LLM disciplines, mapped

| Discipline | Where it lives here |
|---|---|
| Prompt and context engineering | Versioned task templates for triage, summarisation, reply drafting; retrieval context assembled with source citations, never raw database dumps |
| Retrieval (RAG) | Policy and guidance documents chunked and embedded (pgvector), retrieved passages shown to reviewers with the AI output |
| Tool use and agents | Registered agents with declared purpose, owner and risk tier; tools are allow-listed per agent; consequential tools require human approval |
| Evaluation | Offline evaluation harness and quality gates, see EVALUATION.md; no model or prompt change ships on vibes |
| Guardrails and safety | Input and output checks, PII handling rules, refusal and escalation paths to human review |
| Observability | Every run logged with latency, tokens, cost and human decision; audit events for staff actions |
| Cost and latency management | Local provider cost is genuinely 0; hosted providers metered per run in `ai_interactions` and surfaced in analytics |
| Governance and accountability | Agent registry, risk tiers, human-decision rule, audit trail, masking and least-privilege warehouse roles, see AI_GOVERNANCE.md |

## Deployment shapes

Local: `docker compose up --build` (frontend, backend, Postgres+pgvector,
Redis, MinIO) or `scripts/run-all.sh` with SQLite. AWS: terraform ECS
Fargate behind an ALB, RDS, ElastiCache, S3, Secrets Manager. Kubernetes:
`infra/k8s/` manifests with managed data services. See DEPLOYMENT.md.

## Honest limitations

- The local AI provider is deterministic rules and templates. It proves
  the workflow, governance and evaluation plumbing; it is not a language
  model and makes no quality claim beyond that.
- Snowflake, email, SMS and malware scanning need real accounts and
  credentials. Local implementations record and queue work honestly
  (for example unscanned uploads stay pending or quarantined, never
  marked clean without a scanner).
- No production traffic, customers or performance figures exist for this
  platform. Any number in these docs is either a synthetic-run result,
  labelled as such, or a proposed target, labelled proposed.
