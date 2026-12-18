# Technical Architecture

Logical and physical architecture, service boundaries and infrastructure topology

InsureAI Enterprise planning pack. This document is a plan for a single insurance organisation. It does not claim that any system is built, deployed or in production. Targets are labelled PROPOSED where they are proposals. Example data is synthetic and seed identities use example.test addresses only.


## Architecture principles

- Modular services with clear boundaries, contract first APIs and events, no shared database tables between services.
- AI is a platform capability behind a tool gateway and policy engine, never embedded ad hoc in business services.
- Human approval is a platform workflow service reused by claims, underwriting, fraud, finance, governance and administration.
- Audit is append only and hash chained, written by every service through a shared audit client that fails closed for consequential actions.
- Design for degraded modes: AI, analytics, document extraction and external providers can fail without stopping claims intake or customer tracking.


## Logical architecture

| Layer | Components | Responsibilities |
| --- | --- | --- |
| Experience | Public website, customer portal, staff workspaces, admin console | Responsive web, design system, accessibility, no business rules in client beyond validation mirroring |
| API and integration | API gateway, identity service, rate limiting, webhook receivers | Authentication, authorisation entry, request validation, idempotency, correlation ids |
| Business services | Customer, policy, claims, underwriting, fraud, service, finance, documents, communications | Domain state machines, authority checks, business events, audit emission |
| AI platform | Agent runtime, supervisor, tool gateway, context service, RAG, prompt registry, model routing, evaluation, observability | Cited AI assistance under policy, tracing, cost and quality control |
| Governance and security | Policy engine, approval workflow, AI governance, security monitoring, audit service | RBAC and ABAC decisions, approvals, inventory, incidents, immutable evidence |
| Data platform | Ingestion, pipelines, Snowflake layers, catalog, lineage, quality, analytics APIs | Governed data products, freshness, masking, metric definitions |
| Platform | Container platform, queues, object storage, cache, secrets vault, observability stack | Reliability, scaling, backup, deployment, alerting |


## Service boundaries

| Service | Responsibilities | Owns data |
| --- | --- | --- |
| Identity service | Registration, login, MFA, sessions, staff SSO federation | Customer and staff identities, credentials references, sessions |
| Customer service | Profile, preferences, notifications, vulnerability flags | Customer record |
| Policy service | Policies, cover sections, endorsements, renewal, cancellation | Policy record and documents metadata |
| Claims service | FNOL drafts, claims, triage, coverage, reserves, settlement proposal, closure | Claim record and state machine |
| Underwriting service | Applications, rules evaluation, recommendation, decisions, exceptions | Application and rule trace |
| Fraud service | Signals, alerts, investigations, entity links, outcomes | Alert and investigation records |
| Service desk service | Support cases, interactions, knowledge, complaints | Case and knowledge records |
| Finance service | Invoices, payments, settlements queue, refunds, ledger postings, reconciliation | Payment and ledger records |
| Document service | Upload, scanning, classification, extraction, viewer, redaction, retention | Document metadata, object storage references |
| Communications service | Conversations, templates, notifications, delivery tracking | Messages and delivery records |
| AI platform service | Agents, runs, tools, context, RAG, prompts, models, routing, evaluation, traces | AI registry, runs and traces |
| Governance service | AI inventory, assessments, controls, approvals, reviews, incidents | Governance records |
| Security and audit service | Policy decisions, security events, audit chain, access logs | Audit and security records, append only |
| Data platform | Pipelines, quality, lineage, catalog, Snowflake datasets, analytics APIs | Warehouse layers and data products |
| Admin service | Users, roles, policies, departments, integrations, flags, configuration | Administration records |


## Physical architecture and infrastructure topology

Proposed topology, to be confirmed against the organisation cloud standards. Stateless services run as containers across at least two availability zones. Managed relational databases per service with automated backup and point in time recovery. Object storage with versioning and immutability options for documents and audit exports. Managed queues for FNOL processing, document scanning and extraction, notifications, pipeline triggers and evaluation runs. Redis style cache for sessions, rate limits and hot reference data, never as system of record. Snowflake warehouse with separate compute warehouses for ingestion, transformation, analytics and AI feature workloads, auto suspend and resource monitors. Secrets in a managed vault with short lived service credentials. All traffic encrypted, private networking between services, public ingress only through the gateway and web tier with web application firewall.

```
[Customers and Staff] -> [CDN and WAF] -> [Web tier] -> [API gateway]
                                                            |
        +-------------------+-------------------+-----------+-----------+
        |                   |                   |                       |
 [Business services]  [AI platform]   [Governance, security,     [Data platform]
  claims, policy,      agents, tools,   audit, policy engine]     pipelines ->
  underwriting,        RAG, routing,                             Snowflake
  fraud, finance       evaluation, traces                        RAW..ANALYTICS
        |                   |                   |                       |
 [Per service DB]   [Vector index,      [Append only audit        [Catalog, lineage,
 [Object storage]    model providers]    store, SIEM export]       quality, metrics]
```


### Environments and deployment

| Environment | Purpose | Data rule |
| --- | --- | --- |
| Development | Build and unit test, synthetic data only | Labelled synthetic data, example.test identities |
| Test | Integration, contract, E2E and AI evaluation suites | Synthetic and anonymised test packs, no production customer data |
| Staging | Release candidate, UAT, pentest, load and accessibility testing | Production like configuration, synthetic data |
| Production | Live service for the single organisation | Classified production data, strict access, full audit |

Deployment uses infrastructure as code, signed container images, dependency and image scanning, blue green or canary rollout with feature flags, database migrations with backward compatibility, and rollback plans for code, prompts, models, routing rules and feature flags. AI changes follow the same pipeline plus evaluation and governance gates by risk tier.


### Integration patterns

- Synchronous APIs for user facing reads and writes with idempotency keys on writes.
- Domain events for cross service reactions, with outbox pattern, schema registry, retries and dead letter queues.
- Signed webhooks from payment and other providers with event id deduplication and replay protection.
- Batch and streaming ingestion into the data platform with source contracts and quarantine.
- Model provider integration only through the model routing layer with data handling terms, pinned versions where possible and fallback.


### Architecture decisions to confirm in build

- Cloud provider and region strategy against data residency and regulatory requirements.
- Build versus buy for identity, document extraction, payment, communications and SIEM.
- Model hosting strategy: provider APIs, private endpoints or self hosted models by data classification and risk tier.
- Vector index choice and embedding model, with re embedding migration plan.
- Event backbone choice and schema governance ownership.


## Service implementation detail

Each service is independently deployable, owns its data, publishes domain events through the outbox, exposes health and readiness endpoints, emits structured logs with correlation ids and never logs sensitive payloads. Synchronous calls use timeouts, retries with backoff only for idempotent operations, circuit breakers and bulkheads so one failing dependency does not cascade.

| Concern | Standard for every service |
| --- | --- |
| API design | Versioned contracts, schema validation, idempotency keys on writes, consistent error envelope, cursor or page pagination declared per endpoint |
| Data ownership | One writer per aggregate, no cross service table access, events for read model updates, reconciliation jobs for eventual consistency |
| Security | Service identity with short lived credentials, policy engine checks, classification aware logging, secrets from vault only |
| Resilience | Timeouts, circuit breakers, queues for asynchronous work, dead letter queues with replay, degraded mode behaviour documented per service |
| Observability | Logs, metrics and traces with business reference correlation, alerts tied to runbooks, dashboards owned by service team |
| Testing | Unit, contract, integration and end to end coverage, synthetic data, performance budgets in pipeline |


### Capacity and scaling notes

Stateless tiers scale horizontally. Queue based processing absorbs FNOL surge, document processing and evaluation workloads. Database scaling uses connection pooling, read replicas for reporting reads and partitioning for audit and trace stores by time. Snowflake compute separates ingestion, transformation, analytics and AI feature workloads with resource monitors. Proposed capacity targets are set in load testing against storm surge scenarios, not assumed in this plan.


### Build versus buy decision record

| Capability | Decision criteria | Guardrails whichever option is chosen |
| --- | --- | --- |
| Identity and MFA | Customer and staff federation, accessibility, fraud controls, cost | No password storage outside identity provider, audit export, exit plan |
| Document extraction | Accuracy on insurance documents, data residency, injection handling | Human confirmation for key fields, document content treated as data |
| Payment provider | PCI scope, settlement reporting, refund and chargeback tooling | Hosted fields only, signed webhooks, reconciliation |
| Model providers | Quality, safety, data handling, version pinning, cost, latency | No training on customer data, routing fallback, evaluation gates |
| Communications | Deliverability, accessibility, template control, audit | Approved templates only, preference and quiet hours enforcement |

