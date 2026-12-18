# InsureAI Enterprise Master Build Specification

Implementation contract for the planning pack in docs/planning. This document is a plan. It does not claim any capability is built or deployed. Targets are labelled PROPOSED. Example and seed data is synthetic and seed identities use example.test addresses only.

## Product contract

- Single insurance organisation, not multi tenant SaaS.
- AI recommends, the policy engine evaluates, a named human approves consequential actions.
- No agent has unrestricted access. Tools run through the policy checked gateway with allow lists, budgets and audit.
- Fraud language is probabilistic only, with reasons and uncertainty.
- Every consequential action is auditable, including AI runs, tool calls, policy decisions and approvals.
- Data classification PUBLIC, INTERNAL, CONFIDENTIAL and RESTRICTED applies at every layer.

## Identifier conventions

| Prefix | Meaning | Example |
| --- | --- | --- |
| REQ | Requirement | REQ-001 |
| WF | Workflow | WF-007 |
| UI | Screen ticket | UI-042 |
| API | Endpoint contract | API-025 |
| DATA | Data entity | DATA-003 |
| AI | Agent or AI capability | AI-002 |
| SEC | Security control | SEC-006 |
| GOV | Governance control | GOV-003 |
| TEST | Test case or suite | TEST-001 |
| DEV | Development ticket | DEV-001 |

Identifiers are stable. Never reuse an identifier for a different meaning. New requirements, screens, endpoints and entities take the next number in sequence and update the traceability matrix in the same change.

## Epics, features, stories and ticket structure

Epics map to requirement modules. Features map to workflows and screen groups. Stories map to requirements and screens. Development tickets DEV-001 onwards align to requirement order in the traceability matrix for the primary build ticket, with additional tickets created per screen, endpoint and test suite as needed.

| Epic | Requirement module | Requirements | Primary workflows |
| --- | --- | --- | --- |
| EPIC-01 Customer and Public | Customer and Public | REQ-001 to REQ-010 (10) | WF-001 WF-002 WF-004 |
| EPIC-02 Claims and FNOL | Claims and FNOL | REQ-011 to REQ-024 (14) | WF-007 WF-014 |
| EPIC-03 Policy | Policy | REQ-025 to REQ-030 (6) | WF-004 WF-005 |
| EPIC-04 Underwriting | Underwriting | REQ-031 to REQ-038 (8) | WF-015 |
| EPIC-05 Fraud and Risk | Fraud and Risk | REQ-039 to REQ-046 (8) | WF-016 |
| EPIC-06 Customer Service | Customer Service | REQ-047 to REQ-052 (6) | WF-021 WF-011 |
| EPIC-07 Documents | Documents | REQ-053 to REQ-058 (6) | WF-008 WF-014 |
| EPIC-08 Communications | Communications | REQ-059 to REQ-063 (5) | WF-011 WF-021 |
| EPIC-09 AI Platform and Agents | AI Platform and Agents | REQ-064 to REQ-079 (16) | WF-017 WF-026 |
| EPIC-10 AI Governance | AI Governance | REQ-080 to REQ-086 (7) | WF-019 WF-026 |
| EPIC-11 AI Security | AI Security | REQ-087 to REQ-092 (6) | WF-020 WF-017 |
| EPIC-12 Data Engineering and Snowflake | Data Engineering and Snowflake | REQ-093 to REQ-102 (10) | WF-018 |
| EPIC-13 Security and Access | Security and Access | REQ-103 to REQ-111 (9) | WF-020 WF-023 WF-024 |
| EPIC-14 Finance | Finance | REQ-112 to REQ-116 (5) | WF-006 WF-022 |
| EPIC-15 Non Functional and Platform | Non Functional and Platform | REQ-117 to REQ-125 (9) | WF-017 WF-025 |

Ticket structure for every DEV ticket:

- Title with requirement, screen or endpoint identifier.
- User story: as a persona, I need capability, so that outcome.
- Acceptance criteria as testable statements, including error, permission denied and expired session states where relevant.
- Linked REQ, WF, UI, API, DATA, AI, SEC or GOV and TEST identifiers.
- Data classification, retention and audit behaviour.
- AI behaviour where relevant: inputs, outputs, citations, uncertainty, human approval, evaluation dataset and gate.
- Security and accessibility checks required before done.
- Definition of done checklist result and evidence links.

## Build phases 1 to 19

| Phase | Name | Scope and exit evidence |
| --- | --- | --- |
| 1 | Foundations and identity | Repo, environments, SSO and MFA, RBAC and ABAC core, audit service, design system shell. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 2 | Public website and customer account | Public pages, registration, login, profile, security settings, notifications. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 3 | Policy and payments | Policy record, documents, billing, provider payments, receipts, reconciliation basics. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 4 | Claims FNOL and handler workspace | FNOL, queue, claim detail, evidence, coverage, tasks, communications. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 5 | Settlement and finance controls | Reserves, approval authority, settlement queue, dual control payment, refunds. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 6 | Underwriting | Applications, rules engine, risk presentation, recommendation, human review, decline wording. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 7 | Fraud and risk | Signals, alerts, investigation workspace, entity graph, outcome feedback. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 8 | Customer service and knowledge | Search with verification, cases, interaction history, knowledge base, complaints. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 9 | Document platform | Ingestion, scanning, classification, extraction, viewer, citations, redaction, retention. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 10 | AI platform core | Agent registry, supervisor, tool gateway, policy checks, context packages, tracing. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 11 | Specialist agents | Claims, policy, underwriting, fraud, service, document, research and reporting agents. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 12 | RAG and prompt management | Knowledge sources, ingestion, retrieval explorer, prompt registry, versioning and tests. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 13 | Evaluation and model lifecycle | Golden datasets, evaluation runs, model registry, routing, fine tuning, benchmarks, optimisation. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 14 | LLM observability | Trace explorer, token, cost, latency, quality, drift, error and incident dashboards. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 15 | AI governance and AI security | Inventory, assessments, controls, approvals, reviews, injection and DLP defences, red teaming. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 16 | Security operations and audit | Security events, investigations, access logs, audit search, AI and data access audit. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 17 | Data engineering and Snowflake | Sources, pipelines, RAW to ANALYTICS layers, quality, lineage, catalog, freshness. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 18 | Analytics and reporting | Domain analytics, governed explorer, report builder, scheduled reports, executive dashboards. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |
| 19 | Hardening, UAT and launch readiness | Pentest remediation, performance, accessibility audit, DR test, training, go live gate. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |

Phases are sequential for foundations and parallelisable only where dependencies allow. AI phases depend on identity, policy engine, audit, document platform and evaluation foundations. Analytics phases depend on source contracts and curated datasets. Launch hardening is a gate, not a buffer.

## Demo scenario acceptance: 24 steps

The demo uses synthetic data and example.test seed identities only. It passes only when every step works end to end on staging, audit and AI traces are inspectable, and no step relies on manual database edits.

1. Visitor reads Home, Insurance Products and Claims Information, then starts sign up.
2. Customer registers with an example.test seed identity, verifies email and sets up MFA.
3. Customer logs in, sees dashboard with a seeded policy, payment due and no open claims.
4. Customer opens Policy Details, checks cover, limits and excess, downloads the schedule.
5. Customer makes a premium payment through the provider test flow and downloads the receipt.
6. Customer reports a claim through FNOL steps 1 to 4, uploads photo evidence and submits.
7. Customer receives claim reference, tracks status and reads the next action.
8. Claims handler logs in with staff SSO and MFA, sees the claim in the queue with SLA badge.
9. Handler opens Claim Detail, reviews AI Claim Summary and follows citations to evidence.
10. Handler runs Coverage Analysis, checks wording citations, limits and excess calculation.
11. Handler identifies missing evidence, sends a clear request, customer uploads it from the portal.
12. Fraud signals are checked, score band and reasons shown in probabilistic language, no adverse action taken.
13. Handler proposes settlement with calculation, manager approves within authority in Claim Approval.
14. Finance analyst prepares settlement payment, finance manager releases under dual control.
15. Customer receives settlement notification, sees payment detail and claim timeline update.
16. Handler closes claim with outcome letter, customer sees closure and reopen route.
17. Underwriter reviews a seeded application, checks rule trace and AI analysis, approves with conditions.
18. Customer service agent verifies a customer, opens profile and history, drafts reply with AI assistant citations and sends after editing.
19. AI engineer opens Agent Run Explorer, inspects the claims agent run, tool calls and policy decisions.
20. AI engineer opens AI Trace Detail, checks spans, tokens, cost, latency and retrieval citations.
21. Governance officer opens AI System Inventory, checks risk tier, approval conditions and review date.
22. Security analyst reviews a simulated prompt injection event from a test document and quarantines the source.
23. Data engineer checks pipeline run, quality results, freshness and lineage into Snowflake CURATED layer.
24. Executive opens Analytics Dashboard, reads claims and AI metrics with definitions, freshness and proposed targets labelled.

## Definition of done

- Acceptance criteria pass, including error, empty, permission denied and expired session states where relevant.
- Unit, integration, API, contract and end to end tests pass. Requirement TEST identifiers are linked with evidence.
- Authorisation tested per role and object scope. Audit events verified, including AI runs, tool calls and approvals where relevant.
- Accessibility checks pass for the surface, keyboard and screen reader paths verified for customer journeys.
- AI changes pass golden dataset evaluation, safety, fairness and injection suites at proposed thresholds approved by governance.
- Data changes include contract tests, quality rules, lineage, catalog entry, freshness and masking verification.
- Security scanning passes, findings triaged, secrets absent from code, logs and screens.
- Documentation, runbooks, templates and customer wording updated and approved where customer facing.
- Feature flag, rollout, monitoring, alerting and rollback plan in place.
- Traceability matrix and screen backlog updated in the same change.

## Planning pack inventory

- 01_SYSTEM_REQUIREMENTS.pdf
- 02_UI_UX_SCREEN_SPECIFICATION.pdf
- 03_USER_WORKFLOWS_WIREFRAMES.pdf
- 04_USER_RESEARCH.pdf
- 05_TECHNICAL_ARCHITECTURE.pdf
- 06_DATA_ARCHITECTURE.pdf
- 07_API_EVENT_CONTRACTS.pdf
- 08_STATE_MACHINES.pdf
- 09_AI_ENGINEERING_EVALUATION.pdf
- 10_THREAT_MODEL_PENTEST.pdf
- 11_PERMISSION_MATRIX.pdf
- 12_OPERATIONS_SRE.pdf
- 13_TEST_STRATEGY.pdf
- 15_MASTER_BUILD_SPECIFICATION.md
- MASTER_TRACEABILITY_MATRIX.xlsx
- SCREEN_BUILD_BACKLOG.xlsx
- COMPLETENESS_AUDIT.md
- Editable Markdown sources and generator in docs/planning/source.

