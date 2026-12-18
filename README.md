# InsureAI Enterprise

![InsureAI Enterprise staff operations dashboard](docs/assets/dashboard.png)

An end-to-end enterprise insurance operating system for a single insurance organisation: public website, customer portal, claims and First Notification of Loss (FNOL), policy management, underwriting, fraud and risk investigation, document management, customer communications, staff operations, AI agents with human approval, RAG with citations, data engineering with a Snowflake-ready warehouse design, AI governance, AI security, RBAC and ABAC, and a hash-chained audit trail.

This is not a multi-tenant SaaS product and it is not a chatbot. AI is embedded in the workflow but never has unrestricted authority: AI recommendation, then policy evaluation, then risk classification, then human approval where required, then execution.

All data in this repository is synthetic and labelled as such. Seed users use example.test addresses only. No real personal data, no secrets, and no external API keys are required to run the system locally.

## Delivery batches

- Batch 1, 18 December 2026: planning pack, core platform (public site, customer portal, FNOL with document upload, claim tracking, staff operations, claims workspace, RBAC/ABAC, audit), AI gateway with local provider, agents, RAG, human approval queue, Docker Compose, CI, this README with a real dashboard screenshot.
- Batch 2, 19 December 2026 (final): data engineering and Snowflake layers, Terraform and Kubernetes, remaining depth in underwriting, fraud, finance and customer service, governance, security, observability and evaluation hardening, full retest of localhost workflows, final push. See REPO.md for the exact list and status.

## Quickstart

### Option A: Docker Compose (one command)

```bash
cp .env.example .env   # set a real JWT_SECRET before any shared deployment
docker compose up --build
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000 (OpenAPI docs at http://localhost:8000/docs, health at http://localhost:8000/health)
- PostgreSQL with pgvector, Redis and MinIO object storage start alongside, with healthchecks. Migrations and synthetic seed data run automatically on backend start.

### Option B: direct dev run (no Docker)

```bash
# Backend, terminal 1
python3 -m venv .venv && .venv/bin/pip install -r backend/requirements.txt
cd backend && ../.venv/bin/uvicorn app.main:app --port 8000

# Frontend, terminal 2
cd frontend && npm install && npm run build && npm run start
```

The backend runs on SQLite with zero external services when DATABASE_URL is unset, and on PostgreSQL when DATABASE_URL is provided. First start seeds synthetic demo data (Argon2id hashing of seed users takes a few seconds).

### Demo sign-in (synthetic)

Password for all seed users: `ChangeMe123!` (override with SEED_PASSWORD). Change or disable seed data before any real deployment.

| Role | Email |
| --- | --- |
| Customer | customer@example.test |
| Claims Handler | claims@example.test |
| Claims Manager | manager@example.test |
| Underwriter | underwriter@example.test |
| Fraud Analyst | fraud@example.test |
| Customer Service Agent | service@example.test |
| Finance | finance@example.test |
| Compliance Officer | compliance@example.test |
| AI Governance Officer | governance@example.test |
| Security Analyst | security@example.test |
| Data Engineer | data@example.test |
| Data Analyst | analyst@example.test |
| System Administrator | admin@example.test |
| Executive | executive@example.test |
| Auditor | auditor@example.test |

Customer portal: http://localhost:3000/login. Staff operations: http://localhost:3000/staff/login.

## Business problem

Insurance operations are fragmented across claims, policy administration, underwriting, fraud, documents, communications and reporting systems. Handlers re-key information, customers cannot see claim status, evidence is scattered, and AI tools are often bolted on without permissions, evaluation or audit. InsureAI Enterprise puts the full lifecycle in one governed system: customer, registration, quote and policy, policy management, claim, evidence collection, assessment, fraud and risk analysis, human review, settlement or decision, customer communication, analytics, continuous improvement.

## Product features

- Public website: home, about, products, insurance, claims information, technology, security, AI, contact, privacy, terms, accessibility. Responsive, accessible, SEO metadata.
- Customer registration with email verification, password creation (Argon2id), MFA TOTP setup, personal information, address, consent, account lockout, refresh-token rotation with reuse detection, session management and revocation.
- Customer portal: dashboard, policies with coverage, premium, excess and documents, claims with a six-stage tracker (Submitted, Initial Review, Evidence Review, Assessment, Decision, Settlement), payments, documents, messages, profile, security settings, notifications, support.
- FNOL claim reporting: select policy, incident type, date, location, description, people, vehicles and assets, evidence upload (PDF, DOCX, JPG, PNG with extension, MIME, magic-byte and size validation, local malware signature checks), review, submit, claim number.
- Staff operations: dashboard, claims queue and search, claim workspace with AI summary, coverage analysis, exclusions, missing evidence, risk indicators, confidence and citations, assignment, investigation, communication, tasks, approval, settlement review, closure.
- Underwriting workspace: applications, applicant profile, risk information, supporting documents, policy rules, AI analysis, recommendation, human decision, escalation, audit.
- Fraud and risk workspace: alerts, potential anomaly signals, duplicate claim checks, related entities, historical activity, investigation cases. Language stays probabilistic: a potential anomaly is a reason to investigate, never proof of fraud.
- Customer service, finance (payments, settlement queue, reports), document management, communications, tasks, notifications, enterprise search with permission filtering, reporting and analytics.
- AI operations: AI systems inventory, agent registry, agent run and trace explorer, model registry, model routing, prompt registry with version history, context explorer, RAG dashboard and retrieval explorer, evaluation, fine-tuning, optimisation and LLM observability (latency, tokens, cost, errors, drift, incidents).
- AI governance: inventory, use cases, risk and impact assessments, controls, approvals, reviews, incidents, reports.
- Security operations: security events, access logs, authentication events, suspicious activity, prompt injection events, tool abuse events, DLP events, investigations.
- Audit: search, event detail, user activity, AI audit, data access audit, hash chain verification.
- Data platform views: pipelines, data quality, lineage, catalog, freshness, analytics, warehouse layer explorer.
- Administration: users, roles, permissions, access policies, departments, system configuration, integrations, API keys (hashed), feature flags, notification configuration.

The full 206-screen inventory is specified ticket by ticket in docs/planning/02_UI_UX_SCREEN_SPECIFICATION.pdf and tracked in docs/planning/SCREEN_BUILD_BACKLOG.xlsx. Implemented routes group sub-views into tabbed module pages where screens are views of one workspace.

## System architecture

```text
                         PUBLIC INTERNET
                                |
                         CDN / WAF / TLS
                                |
                     +----------+----------+
                     |                     |
               Public Website       Application
                     |                     |
                  Next.js            API Gateway
                                           |
                          +----------------+----------------+
                          |                |                |
                       Identity         Core API        AI Gateway
                       Service          Services             |
                          |                |        +--------+--------+
                          |                |        |        |        |
                          |                |       RAG     Agents   Models
                          +----------------+--------+--------+--------+
                                           |
                                +----------+----------+
                                |          |          |
                            PostgreSQL   Redis    Object Storage
                            (pgvector)            (MinIO / S3)
                                |
                         Event / Queue Layer
                                |
                         Data Engineering
                                |
                         +------+------+
                         |             |
                    Data Lake      Snowflake
                         |             |
                         +------+------+
                                |
                         Analytics / BI
```

Modular monorepo: frontend, backend, ai, rag, agents, data, data-engineering, snowflake, security, governance, evaluation, infra, terraform, docker, tests, docs, scripts. Implementation packages for AI, RAG and agents live under backend/app so the API and AI share one deployable core service, with top-level directories holding registries, datasets, fine-tuning, benchmarks and documentation. See docs/ARCHITECTURE.md and docs/planning/05_TECHNICAL_ARCHITECTURE.pdf.

## Frontend architecture

Next.js App Router, TypeScript, Tailwind CSS. Shared enterprise components: app shell with role-aware sidebar, data tables with search, filters and pagination, status badges, stat cards, timelines, evidence panels with citations, confidence indicators, approval controls, loading, empty, error and permission-denied states, SVG charts. Accessible: semantic HTML, labels, focus states, skip link, keyboard navigation, responsive layouts. Dashboard figures come from the API; if the API is unavailable the UI says so instead of showing invented numbers.

## Backend architecture

Python, FastAPI, SQLAlchemy, Pydantic, Alembic migrations. Clean separation of API, application, domain, infrastructure, AI, data and security concerns. 101 API paths and 119 operations under /api/v1, OpenAPI at /docs, consistent error shape, pagination, filtering and validation on every endpoint. Claim state machine enforced server-side (draft, submitted, triaged, under review, evidence required, investigation, decision, settlement, closed, with appeal and reopen), invalid transitions return 409. Outbox events drive tasks and notifications. Audit events are append-only and hash-chained.

## AI architecture

An AI Gateway sits between the application and every model: authentication, authorisation, model routing, prompt management, token limits, safety checks, cost controls, logging and evaluation. Providers sit behind an abstraction: a local deterministic provider (real rule-based and extractive analysis with citations, clearly labelled, zero cost, no API key), plus cloud and self-hosted provider adapters activated by environment credentials that fail clearly when not configured rather than faking responses. The model router chooses by task, complexity, sensitivity, latency requirement, cost, availability and confidence. See docs/planning/09_AI_ENGINEERING_EVALUATION.pdf.

## RAG architecture

Documents, ingestion, parsing, OCR text extraction where available, cleaning, classification, chunking, metadata enrichment (document id, type, policy id, department, classification, access level, source, version), embeddings, hybrid keyword plus vector retrieval, reranking by score fusion, permission filtering, context assembly, model, cited answer. Locally, deterministic hashing embeddings are stored as JSON so RAG runs on SQLite; the interface is pgvector-ready for PostgreSQL. Every AI statement about coverage cites the retrieved clause.

## Agent architecture

Supervisor agent routing to specialist agents: Claims, Policy, Underwriting, Fraud/Risk, Customer Service, Document, Research, Reporting. Each agent has an identity and a tool allowlist; agents never inherit all system permissions. The secure tool layer defines every tool with name, description, required role, required permission, input schema, output schema, risk level, audit requirement and approval requirement, enforced in code. High-risk tools such as approving a claim payment or binding a policy create a human approval item instead of executing. The approval queue supports approve, reject, modify, request more information, escalate and feedback, and every human decision is recorded.

## Data architecture

Operational systems feed an event and ETL layer into raw storage, cleaning, validation, transformation and curated datasets, then Snowflake for analytics, reporting, ML datasets, AI evaluation and business intelligence. Data quality checks cover nulls, duplicates, referential integrity, schema, range, freshness, uniqueness and consistency, with rejected records sent to a dead-letter queue with reasons. Lineage records source, transformation, owner, timestamp, schema and quality status. Classification: PUBLIC, INTERNAL, CONFIDENTIAL, RESTRICTED, with access decisions based on classification. See docs/DATA_ARCHITECTURE.md.

## Snowflake architecture

Logical layers RAW, STAGING, CLEAN, CURATED, ANALYTICS, with datasets for customers, policies, claims, payments, documents, communications, agents, AI interactions, fraud alerts, underwriting decisions, staff activity and audit events. DDL, load scripts, analytical models, masking policies and a least-privilege role model live in snowflake/. Snowflake itself is an integration boundary activated by account credentials; locally, warehouse tables mirror the same layers so analytics work with no external account. No fake Snowflake connection is claimed anywhere.

## Security architecture

Argon2id password hashing, MFA TOTP, JWT access tokens with refresh rotation and reuse detection, session revocation, account lockout, rate limiting, RBAC plus ABAC (role, department, claim ownership, assignment, data classification) enforced server-side on every sensitive endpoint, IDOR protection (another customer's record returns 404), upload validation with magic bytes and local malware signature checks, hashed API keys, secret management via environment, TLS and secure headers at the edge, encryption at rest in cloud deployment, WAF-ready architecture, and an immutable-style hash-chained audit trail. AI security covers prompt injection and indirect injection via documents, tool abuse, excessive agency limits, output validation, DLP checks for secrets and sensitive data, and security event recording. See docs/SECURITY.md and docs/THREAT_MODEL.md.

## AI governance

A dedicated governance module holds the AI inventory (purpose, owner, model, data sources, risk level, deployment status, evaluation status, human oversight, known limitations, controls, incidents, last review) and the lifecycle: use case registration, risk screening, proportional risk classification, impact assessment, controls, approval, deployment, monitoring, periodic review. Not every AI system is automatically high risk. See docs/AI_GOVERNANCE.md.

## Eight LLM engineering disciplines

| Discipline | Implementation |
| --- | --- |
| Prompt Engineering | Versioned prompts, structured outputs, evaluations |
| Context Engineering | Dynamic context assembly, token budgeting, memory |
| Fine-tuning | LoRA/QLoRA training pipeline |
| RAG | Hybrid retrieval, embeddings, reranking, citations |
| Agents | Supervisor + specialist agents + tools |
| Deployment | Docker, Kubernetes, CI/CD |
| LLM Optimisation | Quantisation, routing, caching, benchmarking |
| LLM Observability | Tracing, metrics, cost, latency, failures |

Details: prompt registry with ID, version, owner, dates, purpose, model, evaluation results and approval status; context orchestration combining user, permissions, conversation, policy, claim, documents, retrieved knowledge, tool results, business rules and memory, with context, retrieved, dropped and final token counts traced; fine-tuning pipeline for document classification with deduplication, PII handling, quality filtering, labelling, instruction formatting, train/validation/test split, LoRA/QLoRA configuration, evaluation, model registry and approval (data preparation and a baseline classifier run locally, GPU training is a documented boundary); optimisation benchmarking harness that measures the local providers; observability tracing every AI request with trace id, user, agent, model, prompt version, tokens, latency, tools called, retrieval results, errors, confidence, escalation and final outcome, with redaction in dashboards.

Measured locally on synthetic inputs by actually running the harness (ai/benchmarks/results.json): local provider claim analysis averaged 0.07 ms over 200 iterations, document classification 0.001 ms, embedding 0.06 ms. Fine-tuning data preparation: 242 raw records, 162 after deduplication and quality filtering, split 113 train, 24 validation, 25 test; a local Naive Bayes baseline scored 0.96 accuracy on the 25-record synthetic test set (ai/fine_tuning/baseline_results.json). These are local synthetic measurements, not production claims.

## Data engineering lifecycle

| Layer | Implementation |
| --- | --- |
| Source | Operational systems |
| Ingestion | ETL / events / CDC-ready architecture |
| Raw | Raw data storage |
| Cleaning | Data quality pipeline |
| Transformation | Curated datasets |
| Warehouse | Snowflake |
| Modelling | Analytical models |
| Governance | Ownership, classification, lineage |
| Analytics | Dashboards |
| AI | Evaluation/training datasets |
| Monitoring | Data quality and freshness |

Lifecycle: generation, ingestion, storage, cleaning, validation, transformation, modelling, quality, governance, analytics, ML/AI, monitoring, feedback. A scalable synthetic generator can produce 10,000 customers, 15,000 policies, 8,000 claims, 50,000 documents, 100,000 claim events and 100,000 audit events; the dev seed is deliberately smaller.

## Security controls

| Area | Controls |
| --- | --- |
| Identity | MFA, secure sessions |
| Access | RBAC / ABAC |
| API | Authentication, validation, rate limiting |
| Data | Encryption, classification |
| AI | Prompt injection protection |
| Agents | Tool permissions |
| Documents | Malware scanning |
| Secrets | Secret management |
| Audit | Immutable-style audit trail |
| Infrastructure | IaC, security scanning |
| SDLC | DevSecOps |
| Testing | SAST/DAST/pentest-ready |

## SDLC

Discovery, requirements, architecture, UX, data model, threat model, implementation, unit tests, integration tests, AI evaluation, security tests, performance tests, staging, acceptance testing, production, monitoring, continuous improvement. The planning pack in docs/planning/ is the source of truth: system requirements (27 pages), UI/UX screen specification with all 206 tickets (210 pages), user workflows and wireframes, user research labelled as desk research and hypotheses, plus technical architecture, data architecture, API and event contracts, state machines, AI engineering and evaluation, threat model and penetration testing plan, permission matrix, operations and SRE, test strategy, master build specification, traceability matrix (125 requirements) and screen build backlog (206 screens).

## CI/CD

GitHub Actions on every push: backend lint and tests on SQLite, frontend install, typecheck and build, data pipeline smoke test, AI evaluation, secret scanning, dependency audits, CodeQL, and container builds for frontend and backend with compose validation. Pipeline shape: pull request, lint, unit tests, security scan, build, integration tests, AI evaluation, container build, staging, smoke tests, approval, production.

## Testing

Unit tests for business logic, state machines, RBAC, prompt injection detection, tool permissions, context budgeting and routing. Integration tests for API, database, AI gateway, RAG and document storage. End-to-end demo scenario test: customer registers, verifies, sees a policy, reports an accident, uploads photo, police report and repair estimate, claim is created, documents are processed, AI extracts information, RAG retrieves policy clauses with citations, claims and risk agents analyse, summary and recommendation are produced, the policy engine gate creates a human approval, the handler approves, the customer is notified, claim status updates, the audit hash chain verifies, the warehouse refresh runs, and the AI trace is recorded. Security tests cover IDOR, broken access control, privilege escalation, file upload abuse, expired sessions, prompt injection, tool abuse and data leakage. Current status: 29 backend tests passing locally, frontend build passing with 56 static pages. See docs/TESTING.md.

## Evaluation

Golden datasets for coverage extraction, policy interpretation, claim classification, document classification, fraud signals, summarisation, structured output and RAG accuracy. Metrics: accuracy, precision, recall, F1, faithfulness, citation accuracy, tool selection accuracy, structured output validity, hallucination rate, escalation accuracy, latency and cost. A new model or prompt must pass regression gates and approval before production; nothing auto-deploys. See docs/EVALUATION.md.

## Performance

Benchmarks are recorded only from runs actually executed, with method stated (see the optimisation figures above). Load, throughput and concurrency testing against production-like infrastructure is part of the batch 2 hardening and the operations specification; no scalability claim is made without a test behind it.

## Optimisation

Model routing between small, medium and large models by task complexity and sensitivity, prompt compression, caching, batching, and quantisation options (FP16, INT8, INT4) for self-hosted models, measured on latency, throughput, tokens per second, memory, CPU, GPU, cost and quality in the optimisation dashboard and benchmark harness.

## Observability

Metrics, logs and traces with OpenTelemetry-ready instrumentation: API latency and error rate, database latency, queue depth, AI latency, model failures, token consumption, cost, RAG failures, agent failures, security events, prompt drift and model drift. Operators can drill from organisation to AI system to agent to run to trace to tool call to prompt to model to output.

## Threat model

Covered threats include customer and staff misuse, administrator abuse, external attackers, malicious documents, malicious prompts, compromised APIs and models, insider threat, stolen credentials and third-party integrations, each with attack vector, impact, likelihood, control, detection, response and residual risk. AI failure modes (hallucination, incorrect retrieval, stale documents, wrong tool selection, malformed outputs, model outage, timeout, prompt injection, data leakage, agent loops, excessive tool calls, incorrect escalation, drift) have graceful fallbacks, including human escalation and degraded manual workflows. See docs/THREAT_MODEL.md and docs/planning/10_THREAT_MODEL_PENTEST.pdf.

## Deployment

Docker Compose for local and single-host deployment; Terraform for AWS (VPC, ALB with TLS, ECS Fargate, RDS PostgreSQL, ElastiCache Redis, S3, Secrets Manager, CloudWatch, least-privilege IAM); Kubernetes manifests with HPA, network policies and migration jobs. Health endpoints, environment-based configuration, .env.example with every variable documented, no secrets in the repository. See docs/DEPLOYMENT.md and docs/DISASTER_RECOVERY.md (backup, restore, RPO and RTO proposed targets, recovery procedures).

## Known limitations

- The local AI provider is rule-based and extractive, not an LLM. Cloud and self-hosted model providers are adapters behind environment credentials and are not connected in this repository.
- Hashing embeddings are weaker than trained embeddings; pgvector is interface-ready and used when PostgreSQL is configured, with a JSON fallback locally.
- Malware scanning locally is signature and header checks, not a full antivirus engine; production should connect a scanning service.
- OCR covers text and PDF text layers locally; scanned image OCR is an integration boundary.
- Rate limiting is in-process locally; Redis is provisioned in Compose and cloud for a shared limiter.
- Object storage is a local directory in direct dev run, MinIO in Compose, S3 in cloud.
- Snowflake, email and SMS are documented integration boundaries with working local equivalents (warehouse tables, in-app notifications). No external connection is faked.
- No fine-tuned model is claimed; the pipeline, configuration and baseline evaluation are real, GPU training requires suitable hardware and dependencies.
- Docker was not available in the build environment, so Compose was YAML-validated and the same services were verified by direct dev run on localhost; container builds run in CI.
- All figures on dashboards come from the seeded synthetic dataset and real AI run traces. Nothing here is evidence of production use, customers or revenue.

## Future roadmap

- Batch 2 final push (19 December 2026): data engineering and Snowflake layers, Terraform and Kubernetes, module depth, governance, security, observability and evaluation hardening, full localhost retest.
- Connect a cloud model provider behind the gateway and compare quality, latency and cost against the local provider on the golden datasets.
- Trained embeddings with pgvector in production, reranker model, and RAG quality regression suite in CI.
- Full antivirus and OCR services, email and SMS providers, payment provider integration.
- Performance and load testing on production-like infrastructure, chaos and failure drills, penetration test execution.
- Regulatory control mapping confirmed with compliance for the deploying organisation's permissions.

## Documentation

- docs/planning/ - the full planning pack (13 PDFs, master build specification, traceability matrix, screen backlog, completeness audit, editable sources)
- docs/ARCHITECTURE.md, docs/SECURITY.md, docs/AI_GOVERNANCE.md, docs/DATA_ARCHITECTURE.md, docs/THREAT_MODEL.md, docs/API.md, docs/DEPLOYMENT.md, docs/TESTING.md, docs/EVALUATION.md, docs/DISASTER_RECOVERY.md, docs/CONTRIBUTING.md
- REPO.md - repository, batch status, localhost run commands, test results and remaining work
