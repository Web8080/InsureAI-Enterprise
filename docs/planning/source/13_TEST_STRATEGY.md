# Test Strategy

Unit, integration, API, database, E2E, AI evaluation, security, performance, accessibility, data quality, chaos and UAT

InsureAI Enterprise planning pack. This document is a plan for a single insurance organisation. It does not claim that any system is built, deployed or in production. Targets are labelled PROPOSED where they are proposals. Example data is synthetic and seed identities use example.test addresses only.


## Requirement to test rule

Every requirement REQ identifier maps to at least one TEST identifier in the traceability matrix. A requirement is not done until its tests pass in the pipeline, evidence is linked from the development ticket, and any AI, security, accessibility or data quality test required by its risk profile has passed. Test identifiers TEST-001 onwards align to requirement order for the primary test, with additional suites named by area in this document.

| Test level | Scope | Entry and exit criteria (proposed where numeric) |
| --- | --- | --- |
| Unit | Domain logic, state machine guards, rules, calculations, prompt assembly, policy checks | PROPOSED line coverage target set per service risk, mutation testing for money and authority logic |
| Integration | Service to service contracts, queues, document scanning, payment webhooks, model routing with test doubles | Contract tests pass for every producer and consumer pair |
| API | Auth, authorisation per object, validation, idempotency, rate limits, error envelope, pagination | Negative authorisation tests for every endpoint and role combination in the matrix |
| Database | Migrations, constraints, state history, audit chain, backup restore, retention and deletion propagation | Restore test evidence per release candidate |
| End to end | Customer journeys, FNOL to settlement demo scenario, underwriting, fraud, service, finance dual control | 24 step demo scenario passes on staging with synthetic data |
| AI evaluation | Golden datasets, groundedness, citations, extraction, RAG, fairness, injection, language compliance | Proposed thresholds in AI evaluation document, release blocking defects zero |
| Security | SAST, DAST, dependency and image scanning, OWASP manual testing, AI red team, access control matrix tests | Critical and high findings remediated or risk accepted with expiry |
| Performance | Page and API latency, FNOL surge load, document processing throughput, AI latency and cost under load | Proposed budgets in SRS met at proposed surge volume |
| Accessibility | Automated checks, keyboard, screen reader, zoom, contrast, error handling, alternative formats | Independent WCAG 2.2 AA audit as proposed target before launch |
| Data quality | Pipeline contract tests, quality rules, lineage, freshness, masking, small cohort suppression, metric reconciliation | Critical datasets meet quality and freshness rules in staging rehearsal |
| Chaos and resilience | Provider outage, queue backlog, database failover, AI kill switch, audit failure fail closed | Game days proposed quarterly, degraded modes proven |
| UAT | Business acceptance by claims, underwriting, fraud, service, finance, governance, security and audit users | Signed acceptance per module with defects triaged by severity |


## Test data

- Synthetic data only in development, test and staging, labelled synthetic, seed identities on example.test.
- Claim, policy, application and fraud scenarios cover happy path, ambiguity, vulnerability, complaint, injection, duplicate, surge and failure cases.
- Golden AI datasets are versioned with labelling guidance, adjudication and change approval.
- Production data is never copied to lower environments. Anonymised extracts require data protection approval and re identification risk assessment.


## Defect and release gates

- Severity 1 defects block release. Severity 2 defects require business owner risk acceptance with fix date.
- AI release blocking defects include fabricated citation, injected tool execution, certainty fraud language and material fairness difference.
- Security critical and high findings block launch unless CISO risk acceptance with expiry and compensating controls.
- Accessibility critical barriers on customer journeys block launch.
- Data quality critical failures on board reporting datasets block reporting sign off until cleared or caveated.


## Traceability of testing

Test evidence links requirement, development ticket, build version, environment, data version and result. Evaluation evidence additionally links dataset version, prompt version, model version and routing configuration. Audit and governance reviewers can reconstruct what was tested, with what data, and who accepted residual risk.


## Test suites by module

| Module | Requirements | Suite scope |
| --- | --- | --- |
| Customer and Public | REQ-001 to REQ-010 | Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them. |
| Claims and FNOL | REQ-011 to REQ-024 | Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them. |
| Policy | REQ-025 to REQ-030 | Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them. |
| Underwriting | REQ-031 to REQ-038 | Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them. |
| Fraud and Risk | REQ-039 to REQ-046 | Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them. |
| Customer Service | REQ-047 to REQ-052 | Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them. |
| Documents | REQ-053 to REQ-058 | Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them. |
| Communications | REQ-059 to REQ-063 | Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them. |
| AI Platform and Agents | REQ-064 to REQ-079 | Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them. |
| AI Governance | REQ-080 to REQ-086 | Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them. |
| AI Security | REQ-087 to REQ-092 | Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them. |
| Data Engineering and Snowflake | REQ-093 to REQ-102 | Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them. |
| Security and Access | REQ-103 to REQ-111 | Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them. |
| Finance | REQ-112 to REQ-116 | Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them. |
| Non Functional and Platform | REQ-117 to REQ-125 | Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them. |


### Environments and test evidence

Test environments mirror production configuration with synthetic data. Evidence records build version, data version, prompt and model versions where relevant, environment, tester or pipeline run and result. Flaky tests are quarantined with owner and fix date, never silently ignored in release gates.

