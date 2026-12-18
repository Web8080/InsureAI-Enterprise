# Operations and SRE

Failure modes per component, runbooks, disaster recovery, business continuity and degraded modes

InsureAI Enterprise planning pack. This document is a plan for a single insurance organisation. It does not claim that any system is built, deployed or in production. Targets are labelled PROPOSED where they are proposals. Example data is synthetic and seed identities use example.test addresses only.


## Service tiers and proposed recovery objectives

All RPO and RTO values are PROPOSED and require business impact analysis and restore test evidence before commitment.

| Tier | Services | Proposed RPO and RTO | Degraded mode |
| --- | --- | --- | --- |
| Tier 1 | Customer login, FNOL intake, claim tracking, staff claims workspace, audit writing | PROPOSED RPO 15 minutes, RTO 4 hours | Human process continues, AI assistance optional, status page and customer messaging |
| Tier 2 | Underwriting, fraud, service, finance payments, documents, communications | PROPOSED RPO 1 hour, RTO 8 hours | Queue work, manual payment controls, delayed notifications with customer updates |
| Tier 3 | AI evaluation, analytics, reporting, catalog, training runs | PROPOSED RPO 24 hours, RTO 24 hours | Stale data badges, reporting paused, no operational decision impact |


## Failure modes per component

| Component | Failure mode | Customer and staff impact | Detection, mitigation and runbook |
| --- | --- | --- | --- |
| Web and API gateway | Outage, bad deployment, WAF false positive | Customers cannot sign in or report claims | Synthetic checks, canary rollback, WAF rule review, status page, phone route promotion |
| Identity service | SSO provider outage, MFA provider failure | Staff or customer login blocked | Provider status integration, break glass staff access with dual control, customer messaging, session extension policy review |
| Claims service | Database failure, queue backlog in storm surge | FNOL delays, handler workspace slow | Autoscaling, queue prioritisation for safety and vulnerability, surge staffing playbook |
| Document service | Scanning backlog, extraction provider failure, object storage issue | Evidence unavailable, AI summary degraded | Quarantine visibility, manual document review path, reprocessing queue, integrity checks on recovery |
| AI platform | Model provider outage, evaluation gate failure, cost budget exhaustion | AI assistance unavailable or restricted | Fallback routing, human only mode, kill switch, customer and staff messaging that decisions continue |
| RAG and knowledge | Stale or poisoned source, index corruption | Wrong or uncited answers | Pause source, freshness alerts, reingestion, answer quality monitoring, incident process |
| Payment provider | Webhook delay, provider outage, duplicate events | Payment status uncertainty | Idempotent webhook handling, pending state messaging, reconciliation breaks workflow, never double charge |
| Snowflake and pipelines | Pipeline failure, warehouse cost spike, schema drift | Stale analytics and AI features | Freshness alerts, stale badges, quarantine, backfill approval, resource monitors |
| Audit service | Write failure, hash chain verification failure | Consequential actions blocked by design | Fail closed for consequential actions, incident command, integrity investigation before recovery |
| Communications | Email or SMS provider failure, template error | Customers miss updates | Delivery tracking, retry with backoff, alternative channel by preference, template rollback |
| Security monitoring | SIEM ingestion gap, alert storm | Reduced detection | Ingestion health alerts, local event buffering, manual review of high risk queues |


## Runbooks

- RB-001 Customer portal outage: declare incident, status page, phone route, rollback or failover, customer messaging, post incident review.
- RB-002 FNOL surge: scale queues, prioritise safety and vulnerability, pause non critical AI batch work, surge staffing, proactive customer updates.
- RB-003 AI quality regression: restrict or disable agent, human only mode, identify affected runs and customers, evaluation and governance review before re enable.
- RB-004 Prompt injection campaign: quarantine sources, review injection events, tune detection, check tool denials, security investigation.
- RB-005 Payment provider incident: pending state messaging, webhook replay, reconciliation, duplicate check, finance sign off before closure.
- RB-006 Data pipeline failure: mark datasets stale, alert consumers, quarantine bad records, backfill with approval, quality incident closure.
- RB-007 Suspected data breach: containment, evidence preservation, legal and compliance assessment, notification decision, customer remediation.
- RB-008 Audit integrity failure: freeze consequential actions, preserve evidence, independent verification, executive and auditor notification.
- RB-009 Model provider change: benchmark candidate, drift comparison, routing restriction, governance decision, staged rollout.
- RB-010 Ransomware or destructive attack: isolate, invoke DR, immutable backup restore, regulatory assessment, business continuity operations.


## Business continuity and degraded modes

- Claims intake by phone with manual FNOL capture and later reconciliation if digital intake is unavailable.
- Human only claims, underwriting and service processes documented and trained, with AI assistance treated as optional.
- Manual payment controls with dual authorisation if finance automation is unavailable, recorded for later ledger reconciliation.
- Customer communication templates for outage, delay and degraded service approved by compliance in advance.
- Annual business continuity exercise proposed, including storm surge, provider outage and AI incident scenarios.


## Operational readiness

Launch requires on call rota, alert to runbook mapping, dashboard ownership, backup restore evidence, DR exercise, load and surge test, accessibility audit, pentest remediation, staff training for human only and AI assisted processes, and a go live gate signed by operations, security, compliance, AI governance and business owners.


## Monitoring and alerting standards

| Signal | Alert basis (proposed, tune in operation) | First response |
| --- | --- | --- |
| Customer login failure rate | PROPOSED alert on sustained deviation from baseline by time of day | Check identity provider, attack patterns, status page |
| FNOL submission errors | PROPOSED alert on error rate and queue age | Scale processing, promote phone route if intake impaired |
| AI error and override rate | PROPOSED alert on regression against rolling baseline per agent | Restrict agent, human only mode, incident assessment |
| Tool denial and injection events | PROPOSED alert on spike by source or agent | Quarantine source, security investigation |
| Payment webhook lag | PROPOSED alert when pending payments exceed age threshold | Provider status, replay, customer messaging |
| Pipeline freshness breach | Alert before SLA breach on critical datasets | Mark stale, notify consumers, backfill plan |
| Audit write failure | Immediate critical alert, any occurrence | Freeze consequential actions, incident command |


### Release and change operations

Changes follow risk based approval, staged rollout, feature flags, database migration compatibility and rollback rehearsal. AI, prompt, model and routing changes follow evaluation and governance gates. Emergency changes use break glass approval with retrospective review. Change freeze periods cover peak renewal and known surge events by business decision.

