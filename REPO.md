# InsureAI Enterprise repository and batch status

## Repository

- URL: https://github.com/Web8080/InsureAI-Enterprise
- Visibility: public
- Batch 1 commit: 5f136e994cbee33a6094af04f93d2f4aaafec453, followed by CI fix commits bc201f5, 80b41b8, 4d7e671, e962c0c, 8d635c1 and c25659f (HEAD after batch 1 CI fixes)
- Batch 1 CI: run 50289109828, all 8 jobs success (backend lint and tests, frontend typecheck and build, AI evaluation, data pipeline smoke test, security scans, CodeQL python, CodeQL javascript-typescript, container builds)
- Note for batch 2: the CI fix commits were made through the GitHub API, so pull or rebase local main onto origin/main before committing batch 2
- Batch 1 date: Friday 18 December 2026
- Batch 2 date: Saturday 19 December 2026, final push (scheduled run insureai-enterprise-batch-2-final)

## Localhost dev run (verified 18 December 2026)

Backend on port 8000, frontend on port 3000. Both were started directly in dev (Docker is not installed in the build VM) and smoke-tested with real requests.

```bash
# Backend, terminal 1 (from repo root)
python3 -m venv .venv && .venv/bin/pip install -r backend/requirements.txt
cd backend && ../.venv/bin/uvicorn app.main:app --port 8000

# Frontend, terminal 2 (from repo root)
cd frontend && npm install && npm run build && npm run start
```

- Public website: http://localhost:3000
- Customer login: http://localhost:3000/login (customer@example.test / ChangeMe123!)
- Staff login: http://localhost:3000/staff/login (claims@example.test / ChangeMe123!)
- API health: http://localhost:8000/health and http://localhost:8000/health/ready
- API docs: http://localhost:8000/docs
- Docker Compose alternative: `docker compose up --build` (frontend, backend, PostgreSQL with pgvector, Redis, MinIO; migrations and seed run automatically)

## Batch 1 contents (pushed 18 December 2026)

- Planning pack in docs/planning/: 13 PDFs (system requirements 27 pages, UI/UX screen specification 210 pages with UI-001 to UI-206, workflows and wireframes, user research labelled desk research and hypotheses, technical architecture, data architecture, API and event contracts, state machines, AI engineering and evaluation, threat model and penetration testing plan, permission matrix, operations and SRE, test strategy), 15_MASTER_BUILD_SPECIFICATION.md, MASTER_TRACEABILITY_MATRIX.xlsx (125 requirements), SCREEN_BUILD_BACKLOG.xlsx (206 screens), COMPLETENESS_AUDIT.md, editable sources and generator in docs/planning/source/.
- Core platform: public website (12 pages), customer signup, email verification, login, MFA TOTP, password reset, sessions, customer portal, policies, FNOL claim reporting with document upload and validation, claim tracking, staff login, staff operations dashboard, claims queue and workspace, underwriting, fraud and risk, customer service, finance, documents, communications, tasks, approvals, analytics, governance, security, audit and admin module pages (55 frontend routes, 56 static pages).
- Backend: FastAPI, 101 API paths, 119 operations, Argon2id, JWT with refresh rotation, RBAC plus ABAC on every sensitive endpoint, claim state machine, outbox events, hash-chained audit, synthetic seed data, Alembic migrations, health endpoints.
- AI: gateway with model routing, local deterministic provider with citations (no API key needed), supervisor plus 8 specialist agents, secure tool layer with risk and approval metadata, human-in-the-loop approval queue, RAG with hybrid retrieval and citations, prompt registry, context engineering with token budgeting, AI security checks, evaluation with golden dataset, fine-tuning data preparation and baseline, optimisation benchmark harness, observability traces.
- README.md with the staff operations dashboard screenshot at the top (docs/assets/dashboard.png, real rendered UI with seeded synthetic data, captured 18 December 2026).
- Docker Compose, backend and frontend Dockerfiles, scripts, .env.example, GitHub Actions CI, docs set.

## Batch 1 test results (actually run 18 December 2026)

- Backend test suite: 29 passed, 0 failed (unit, integration, security, AI evaluation, full demo scenario end to end).
- Frontend: npm run build passed, 56 of 56 static pages, type-checked.
- Localhost smoke test: backend /health and /health/ready OK; customer and staff login OK; customer dashboard, policies, staff dashboard and staff claims returned real seeded data; customer role correctly received 403 on staff endpoints; audit endpoint 403 for claims handler and 200 for admin; 16 frontend routes returned 200 including /, /login, /signup, /staff/login, /portal, /staff, /staff/claims, /staff/approvals and /portal/claims/new.
- Planning pack verification: all PDFs open, UI-001 to UI-206 each exactly once, backlog 206 rows, traceability 125 rows, zero em dashes.
- Not container-verified: Docker is absent in the build VM, so Compose was YAML-validated and container builds run in CI. The same services were verified by direct dev run.

## Batch 2 remaining list (final push, Saturday 19 December 2026)

Built locally already and held back from the batch 1 push, to be verified and pushed as the final batch:

- data/ synthetic data generator and data dictionary
- data-engineering/ ETL pipeline (raw, staging, clean, curated, analytics), data quality checks with reports, lineage, dead-letter queue, pipeline tests (16 passing locally)
- snowflake/ DDL for RAW, STAGING, CLEAN, CURATED and ANALYTICS, load scripts, analytical models, masking and grants
- terraform/ AWS infrastructure as code (VPC, ALB, ECS Fargate, RDS, ElastiCache, S3, Secrets Manager, CloudWatch, IAM)
- infra/ Kubernetes manifests (deployments, services, ingress, HPA, network policies, migration job)

Final batch work to complete tomorrow:

1. Push the held directories above and re-enable the CI data pipeline job (it is guarded by a path check until then).
2. Depth and hardening: underwriting, fraud, finance and customer service workflows, governance, security, observability and evaluation screens and APIs verified end to end in the browser, remaining screen backlog items checked against the 206-ticket inventory.
3. Full test and security suites re-run, AI evaluation re-run, localhost workflows re-verified (signup to claim decision to notification to audit to analytics), dashboard screenshot refreshed if the UI changes.
4. README and docs updated to final state, REPO.md updated with the batch 2 commit hash and CI result.
5. Push the final batch and report repo URL, commit, localhost instructions, test results and CI status.

## Honest boundaries

Local AI is rule-based and extractive, not an LLM; cloud model providers, Snowflake, email, SMS, full antivirus and scanned-image OCR are documented integration boundaries with working local equivalents. All data is synthetic. No production use, customers or revenue are claimed.
