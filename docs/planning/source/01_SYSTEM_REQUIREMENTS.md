# System Requirements Specification

InsureAI Enterprise: enterprise insurance operating system for a single insurance organisation

InsureAI Enterprise planning pack. This document is a plan for a single insurance organisation. It does not claim that any system is built, deployed or in production. Targets are labelled PROPOSED where they are proposals. Example data is synthetic and seed identities use example.test addresses only.


## 1. Executive summary

InsureAI Enterprise is a planned enterprise insurance operating system for one insurance organisation. It is not multi tenant SaaS. It brings together a public website, customer portal, claims and first notification of loss (FNOL), policies, underwriting, fraud and risk, documents, communications, customer service, finance, staff operations, an AI platform with agents, retrieval augmented generation (RAG), context engineering, fine tuning, model routing, LLM observability and evaluation, data engineering into Snowflake, AI governance, AI security, role based and attribute based access control (RBAC and ABAC), immutable audit and human approval.

The operating principle is fixed across the whole design. AI recommends. The policy engine evaluates. A named human approves consequential actions. No agent has unrestricted access, no agent sends customer communications directly, no agent moves money, and no agent makes a final cover, underwriting, fraud or settlement decision. Fraud output is probabilistic language only, with reasons and uncertainty, never a statement of proven fact.

This specification is the requirements contract for the build. It uses stable identifiers: REQ for requirements, WF for workflows, UI for screens, API for endpoints, DATA for data entities, AI for agents and AI capabilities, SEC for security controls, GOV for governance controls, TEST for tests and DEV for development tickets. The traceability matrix reconciles these identifiers. Nothing in this document claims a capability is built or deployed. All numeric targets are proposals to be baselined, labelled PROPOSED.


### Scope in and out

| In scope | Out of scope for this plan |
| --- | --- |
| Public website, customer portal, claims and FNOL, policies, underwriting, fraud and risk, service, finance, documents, communications, AI platform and agents, RAG, evaluation, observability, governance, security operations, audit, data engineering, Snowflake analytics, administration | Multi tenant SaaS operation for other insurers, reinsurance treaty management, actuarial pricing model development, investment management, broker portal as a launch surface (design readiness only), native mobile apps (responsive web first) |


### Design principles

- Human decision rights are explicit per action, with authority limits and separation of duties.
- Deterministic rules decide what rules can decide. AI handles summarisation, extraction, drafting and pattern surfacing with citations.
- Least privilege everywhere: users, agents, tools, context packages, datasets and exports.
- Every consequential action is auditable end to end, including AI runs, tool calls, policy decisions and approvals.
- Customer fairness is a functional requirement: explainable declines, appeal routes, vulnerability support and accessible journeys.
- Data is classified PUBLIC, INTERNAL, CONFIDENTIAL or RESTRICTED and handled by classification at every layer.
- Degraded modes are designed, so claims intake continues when AI or analytics components are unavailable.


## 2. Business objectives and measurable outcomes

Objectives are stated with a measure and a proposed target. Every target in this table is PROPOSED and must be baselined against current operations during discovery before it becomes a commitment. No baseline figure is invented in this plan.

| Objective | Measure | Target status |
| --- | --- | --- |
| Reduce claim cycle time | Median days from FNOL to settlement decision | PROPOSED target to be baselined in discovery, example ambition 20 percent reduction in year one, not a forecast |
| Improve first notification completeness | Percentage of FNOL submissions with blocking evidence present | PROPOSED target 80 percent after guided FNOL, to be validated |
| Increase digital self service | Percentage of claims reported and tracked digitally | PROPOSED target 70 percent for eligible claim types |
| Reduce repeat contacts | Repeat contacts per claim within 14 days | PROPOSED target 15 percent reduction from measured baseline |
| Improve underwriting referral turnaround | Median hours from referral to decision | PROPOSED target 4 working hours for standard referrals |
| Control fraud loss fairly | Confirmed fraud savings and false positive burden reported together | PROPOSED, both measures must move acceptably, neither reported alone |
| AI assistance quality | Groundedness and citation accuracy on golden datasets, handler override rate | PROPOSED thresholds in evaluation spec, release gates enforce them |
| AI cost discipline | Cost per completed assisted task by agent | PROPOSED budget per task set after pilot measurement |
| Data freshness and quality | Percentage of critical datasets meeting freshness SLA and quality rules | PROPOSED target 98 percent of critical datasets on time |
| Security and audit readiness | Percentage of consequential actions with complete audit and approval record | PROPOSED target 100 percent, this is a control requirement not an aspiration |
| Accessibility | WCAG 2.2 AA audit pass and assisted route availability | PROPOSED target, independent audit before launch |
| Customer trust | Complaint rate per 1000 claims and post claim satisfaction survey | PROPOSED targets set with compliance after baseline |


## 3. Personas

Twenty eight personas cover customers, operational teams, AI and data teams, security, governance, compliance, audit, executives and administration. Each persona states responsibilities, goals, pain points, permissions, workflows, information needs, risks and success criteria. Permissions here are summaries. The permission matrix document is the authoritative role, resource, action, scope, approval and audit specification.


#### Customer (Customer)

| Field | Detail |
| --- | --- |
| Responsibilities | Manage own policies, report claims, upload evidence, pay premiums and message support |
| Goals | Understand cover, claim quickly, know the next step and who owns it |
| Pain points | Jargon, repeated evidence requests, unclear claim status, fear of making a mistake in FNOL |
| Permissions summary | Own records only, verified identity, step up authentication for sensitive changes |
| Key workflows | Registration, FNOL, evidence upload, payment, messaging, profile and security management |
| Information needs | Policy cover and excess, claim status and next action, payment due dates, decision reasons in plain language |
| Risks | Account takeover, uploading wrong or sensitive documents, missing a deadline |
| Success criteria | Claim submitted without help, status understood at a glance, no repeated requests for the same evidence |


#### Claims Handler (Claims)

| Field | Detail |
| --- | --- |
| Responsibilities | Triage claims, assess cover and evidence, set reserves, communicate, propose settlements |
| Goals | Fair fast decisions, manageable queue, evidence that is easy to review |
| Pain points | Fragmented documents, chasing evidence, unclear cover wording, high caseload |
| Permissions summary | Assigned claims and queue scope, propose decisions, approve within personal authority limit only |
| Key workflows | Queue triage, coverage analysis, evidence review, investigation, settlement proposal, closure |
| Information needs | Cover wording with citations, evidence timeline, reserve history, fraud signals with reasons, customer vulnerability flags |
| Risks | Wrong cover decision, overpayment, poor customer wording, bias from an AI summary |
| Success criteria | Cycle time and quality both improve, decisions cite evidence, reopens fall |


#### Claims Manager (Claims)

| Field | Detail |
| --- | --- |
| Responsibilities | Own queue health, authority approvals, quality sampling, coaching and SLA performance |
| Goals | Balanced workloads, consistent decisions, no SLA surprises |
| Pain points | Invisible bottlenecks, approval queues without context, inconsistent handler practice |
| Permissions summary | Team scope, higher approval authority, quality review, reassignment |
| Key workflows | Approvals, workload balancing, quality sampling, escalation handling |
| Information needs | Queue ageing, approval pack completeness, quality scores, complaint themes |
| Risks | Rubber stamping approvals, inconsistent authority use |
| Success criteria | Approvals decided with full pack, SLA breaches predicted early, quality variance narrows |


#### Underwriter (Underwriting)

| Field | Detail |
| --- | --- |
| Responsibilities | Assess applications, apply policy rules, set terms and conditions, record rationale |
| Goals | Accurate risk selection, clear rules, fast referral handling |
| Pain points | Incomplete applications, opaque external data, manual document checks |
| Permissions summary | Assigned applications, approve or decline within authority, set conditions |
| Key workflows | Application review, risk analysis, recommendation review, approval, decline, escalation |
| Information needs | Risk factors with sources, rule evaluation trace, document verification, prior history within consent |
| Risks | Unfair decline, prohibited factor use, inconsistent terms |
| Success criteria | Decisions explainable to applicant and auditor, referral turnaround improves |


#### Underwriting Manager (Underwriting)

| Field | Detail |
| --- | --- |
| Responsibilities | Own underwriting appetite execution, authority, quality and portfolio mix |
| Goals | Consistent appetite, controlled loss ratio indicators, skilled team |
| Pain points | Appetite drift, exception creep, slow complex cases |
| Permissions summary | Team scope, higher authority, exception approval, rule change proposal |
| Key workflows | Escalations, exception approvals, quality review, appetite reporting |
| Information needs | Decision mix, exception rates, referral reasons, early loss indicators |
| Risks | Exception normalisation, appetite breach |
| Success criteria | Exceptions visible and time bound, decision consistency measured |


#### Fraud Analyst (Fraud and Risk)

| Field | Detail |
| --- | --- |
| Responsibilities | Investigate probabilistic fraud signals, gather evidence, record outcomes fairly |
| Goals | Find genuine fraud without harming honest customers |
| Pain points | False positives, fragmented entity data, pressure to label certainty that does not exist |
| Permissions summary | Investigation scope, evidence access with purpose logging, propose outcomes |
| Key workflows | Alert triage, investigation, entity analysis, decision proposal |
| Information needs | Signal reasons, entity links with sources, claim history, evidence chain of custody |
| Risks | Wrongful accusation, discriminatory signals, evidence mishandling |
| Success criteria | Confirmed outcomes rise while false positive burden and complaints fall |


#### Risk Analyst (Fraud and Risk)

| Field | Detail |
| --- | --- |
| Responsibilities | Monitor portfolio risk, signal quality, emerging patterns and control effectiveness |
| Goals | Early warning of organised activity and control gaps |
| Pain points | Signals without outcome feedback, pattern work in spreadsheets |
| Permissions summary | Risk cases, aggregate analytics, signal quality views, limited case access by assignment |
| Key workflows | Risk case review, pattern analysis, signal tuning proposals |
| Information needs | Outcome labelled signals, pattern summaries, exposure estimates labelled as estimates |
| Risks | Overfitting to past fraud, privacy overreach in entity linking |
| Success criteria | Signal precision tracked, patterns escalated with evidence strength stated |


#### Customer Service Agent (Customer Service)

| Field | Detail |
| --- | --- |
| Responsibilities | Answer contacts, verify identity, resolve queries, raise and follow up cases |
| Goals | Resolve first time, see full customer context, draft replies quickly |
| Pain points | Switching systems, repeating identity checks, outdated knowledge articles |
| Permissions summary | Verified customer scope per contact, case actions, no claim or underwriting decisions |
| Key workflows | Customer search, case handling, AI assisted drafting, escalation |
| Information needs | Policy and claim status, interaction history, approved knowledge with freshness dates |
| Risks | Identity verification failure, wrong information given, vulnerable customer missed |
| Success criteria | First contact resolution improves, repeat contacts fall, quality sampling passes |


#### Customer Service Manager (Customer Service)

| Field | Detail |
| --- | --- |
| Responsibilities | Own service levels, quality, knowledge gaps and complaint prevention |
| Goals | Stable queues, consistent quality, fewer repeat contacts |
| Pain points | Demand spikes, knowledge drift, invisible complaint themes |
| Permissions summary | Team scope, case reassignment, quality review, knowledge approval |
| Key workflows | Queue management, quality sampling, escalation and complaint review |
| Information needs | Contact reasons, queue ageing, quality scores, knowledge gap list |
| Risks | Quality sampling bias, unresolved systemic issues |
| Success criteria | Repeat contact reasons addressed at root, service levels met without quality loss |


#### Finance Analyst (Finance)

| Field | Detail |
| --- | --- |
| Responsibilities | Reconcile payments, process approved settlements and refunds, produce finance reports |
| Goals | Clean reconciliation, no duplicate or wrong payee payments |
| Pain points | Manual matching, unclear settlement packs, late bank files |
| Permissions summary | Finance scope, prepare payments, dual control release with second person |
| Key workflows | Reconciliation, settlement queue, refund preparation, reporting |
| Information needs | Ledger postings, payee verification, settlement approvals, bank status |
| Risks | Wrong payee, duplicate payment, fraud through changed bank details |
| Success criteria | Reconciliation breaks fall, zero duplicate settlements, audit trail complete |


#### Finance Manager (Finance)

| Field | Detail |
| --- | --- |
| Responsibilities | Own financial controls, payment authority, reporting sign off and audit readiness |
| Goals | Controlled cash movement, reliable reporting, clean audits |
| Pain points | Control exceptions buried in volume, period end pressure |
| Permissions summary | Higher payment authority, report sign off, control exception review |
| Key workflows | Payment approval, report sign off, control review |
| Information needs | Exposure by payment type, exception list, reconciliation ageing |
| Risks | Authority misuse, reporting error |
| Success criteria | Exceptions reviewed same day, reports signed off with evidence |


#### AI Engineer (AI Platform)

| Field | Detail |
| --- | --- |
| Responsibilities | Build and operate agents, prompts, RAG, routing, evaluation and observability |
| Goals | Reliable grounded AI that helps staff and never acts beyond policy |
| Pain points | Ungrounded outputs, prompt drift, cost surprises, weak evaluation data |
| Permissions summary | AI platform scope, sandbox and staging promotion by change request, no production customer decision rights |
| Key workflows | Agent build, prompt versioning, RAG tuning, evaluation, incident response |
| Information needs | Traces, evaluation results, failure clusters, cost and latency by task |
| Risks | Prompt injection, data leakage, silent quality regression |
| Success criteria | Evaluation gates block regressions, incidents traced to root cause quickly |


#### ML Engineer (AI Platform)

| Field | Detail |
| --- | --- |
| Responsibilities | Own model lifecycle, fine tuning, benchmarks, optimisation and drift monitoring |
| Goals | Better models promoted safely with measured trade offs |
| Pain points | Training data quality, benchmark gaming, provider version changes |
| Permissions summary | Model registry, training runs, candidate promotion proposal, no unilateral production promotion |
| Key workflows | Dataset preparation, training, benchmarking, drift review |
| Information needs | Benchmark results, data lineage, drift signals, safety evaluations |
| Risks | Biased training data, memorisation of sensitive data, unsafe promotion |
| Success criteria | Candidates beat incumbent on quality and safety before promotion |


#### Data Analyst (Data)

| Field | Detail |
| --- | --- |
| Responsibilities | Build governed analytics, define metrics, answer business questions from curated data |
| Goals | Trusted metrics, fast answers, clear definitions |
| Pain points | Conflicting metric definitions, stale data, access delays |
| Permissions summary | Curated and analytics layers, approved views, masked sensitive columns |
| Key workflows | Analytics, report building, metric definition review |
| Information needs | Metric definitions, freshness, lineage, data quality status |
| Risks | Misleading metric, privacy breach through small cohorts |
| Success criteria | One definition per headline metric, freshness visible on every report |


#### Data Engineer (Data)

| Field | Detail |
| --- | --- |
| Responsibilities | Build pipelines into Snowflake layers, quality rules, lineage and freshness SLAs |
| Goals | Reliable fresh data with contracts and observable failures |
| Pain points | Source schema drift, silent failures, unclear ownership |
| Permissions summary | Pipeline scope, source contracts, backfill with approval for sensitive data |
| Key workflows | Pipeline build, quality incident handling, schema change management |
| Information needs | Run logs, row counts, quality results, lineage, source contracts |
| Risks | Sensitive data in wrong layer, silent data loss, cost blowout |
| Success criteria | Freshness SLAs met, failures alert before consumers notice |


#### AI Governance Officer (Governance)

| Field | Detail |
| --- | --- |
| Responsibilities | Own AI inventory, risk and impact assessments, controls, approvals and periodic review |
| Goals | Every AI system known, risk assessed, approved and reviewed on time |
| Pain points | Shadow AI, stale assessments, evidence scattered across teams |
| Permissions summary | Governance scope, approval workflow, read access to AI metrics and incidents |
| Key workflows | Use case intake, risk assessment, approval, periodic review, reporting |
| Information needs | Inventory, risk tiers, control evidence, incidents, override rates |
| Risks | Approval bottleneck or rubber stamp, unowned AI systems |
| Success criteria | No unregistered AI in production, reviews on schedule, conditions tracked to closure |


#### Security Analyst (Security)

| Field | Detail |
| --- | --- |
| Responsibilities | Monitor events, investigate suspicious activity, respond to AI specific attacks |
| Goals | Detect and contain attacks early, including prompt injection and tool abuse |
| Pain points | Alert fatigue, weak context on AI events, slow containment approvals |
| Permissions summary | Security scope, investigation, containment actions within policy, break glass with approval |
| Key workflows | Event triage, investigation, containment, detection tuning |
| Information needs | Event context, related events, AI traces, access logs, DLP outcomes |
| Risks | Missed insider misuse, over blocking honest users |
| Success criteria | Mean time to contain falls, false positives tuned with evidence |


#### Security Manager (Security)

| Field | Detail |
| --- | --- |
| Responsibilities | Own security posture, incident command, control effectiveness and risk reporting |
| Goals | Measurable posture, rehearsed response, clear residual risk |
| Pain points | Control gaps without owners, incident coordination overhead |
| Permissions summary | Security scope, incident command, policy approval, executive reporting |
| Key workflows | Incident command, control review, risk reporting |
| Information needs | Posture metrics, incident ageing, control test results |
| Risks | Under reporting, unowned residual risk |
| Success criteria | Incidents commanded with timeline and lessons, controls tested on schedule |


#### Compliance Officer (Compliance)

| Field | Detail |
| --- | --- |
| Responsibilities | Own regulatory obligations mapping, conduct outcomes, complaints oversight and policy approval |
| Goals | Demonstrable compliance and fair customer outcomes |
| Pain points | Obligation change tracking, evidence gathering across teams |
| Permissions summary | Compliance scope, read access to decisions and communications, approval of customer wording templates |
| Key workflows | Obligation review, conduct sampling, template approval, regulatory reporting support |
| Information needs | Decision samples, complaint themes, wording versions, audit extracts |
| Risks | Unfair outcomes undetected, late regulatory change adoption |
| Success criteria | Sampling finds issues before complaints do, obligations mapped to controls |


#### Internal Auditor (Audit)

| Field | Detail |
| --- | --- |
| Responsibilities | Independently audit controls, access, AI decisions and financial processes |
| Goals | Complete immutable evidence without operational interference |
| Pain points | Incomplete logs, export delays, scope restrictions |
| Permissions summary | Read only audit scope, export with approval and logging, no operational actions |
| Key workflows | Audit search, user activity review, AI audit, data access audit |
| Information needs | Hash chained audit events, access logs, approval records |
| Risks | Audit trail gaps, independence compromised by access |
| Success criteria | Every sampled action reconstructable end to end |


#### Operations Manager (Operations)

| Field | Detail |
| --- | --- |
| Responsibilities | Coordinate cross team operations, capacity, incidents and service continuity |
| Goals | Predictable service across claims, service and underwriting |
| Pain points | Siloed queues, unclear ownership during incidents |
| Permissions summary | Cross team operational dashboards, incident coordination, no decision authority override |
| Key workflows | Capacity review, incident coordination, service reporting |
| Information needs | Queue health across teams, incident status, capacity forecasts labelled proposed |
| Risks | Local optimisation harming end to end service |
| Success criteria | End to end service levels visible and owned |


#### Head of Claims (Executive)

| Field | Detail |
| --- | --- |
| Responsibilities | Own claims strategy, cost, customer outcomes and transformation priorities |
| Goals | Fair settlements, controlled indemnity spend, trusted claims service |
| Pain points | Cost pressure versus fairness, legacy process debt |
| Permissions summary | Executive dashboards, authority policy approval, no routine case decisions |
| Key workflows | Strategy review, authority policy, major incident oversight |
| Information needs | Indemnity trends, cycle time, complaints, quality and fraud outcomes |
| Risks | Cost cutting that harms fairness or trust |
| Success criteria | Outcomes, cost and complaints move together in the right direction |


#### Head of Underwriting (Executive)

| Field | Detail |
| --- | --- |
| Responsibilities | Own underwriting strategy, appetite, pricing adequacy input and portfolio quality |
| Goals | Profitable growth within appetite and fair access to cover |
| Pain points | Appetite versus growth tension, data quality limits |
| Permissions summary | Executive dashboards, appetite approval, exception policy |
| Key workflows | Appetite review, portfolio review, rule change approval |
| Information needs | Loss indicators, decision mix, exception and decline fairness metrics |
| Risks | Unfair exclusion, adverse selection |
| Success criteria | Growth within appetite with fairness metrics monitored |


#### CIO (Executive)

| Field | Detail |
| --- | --- |
| Responsibilities | Own information systems strategy, data platform and digital service outcomes |
| Goals | Reliable platforms, trusted data, digital adoption |
| Pain points | Legacy constraints, competing priorities, data quality debt |
| Permissions summary | Executive and platform dashboards, investment approval |
| Key workflows | Platform strategy, data governance board, major incident oversight |
| Information needs | Platform health, data quality, adoption, delivery progress |
| Risks | Platform investment without measurable outcome |
| Success criteria | Platform outcomes tied to service and cost metrics |


#### CTO (Executive)

| Field | Detail |
| --- | --- |
| Responsibilities | Own technology architecture, engineering quality, AI platform and technical risk |
| Goals | Safe scalable architecture, engineering excellence, controlled AI adoption |
| Pain points | Architecture drift, AI hype pressure, technical debt |
| Permissions summary | Architecture approval, technical risk acceptance with expiry |
| Key workflows | Architecture review, AI platform oversight, technical incident review |
| Information needs | Architecture decisions, AI evaluation and incident trends, reliability metrics |
| Risks | Uncontrolled AI deployment, architecture bypass |
| Success criteria | No production AI without evaluation and governance gates |


#### CISO (Executive)

| Field | Detail |
| --- | --- |
| Responsibilities | Own security strategy, risk appetite input, regulatory security obligations and assurance |
| Goals | Security that enables the business with known residual risk |
| Pain points | Threat change pace, control cost, insider risk |
| Permissions summary | Security dashboards, risk acceptance approval, incident escalation |
| Key workflows | Security strategy, risk acceptance, board reporting |
| Information needs | Posture, incidents, control assurance, third party risk |
| Risks | Risk acceptance without expiry or owner |
| Success criteria | Residual risks owned, dated and reviewed |


#### Executive (Executive)

| Field | Detail |
| --- | --- |
| Responsibilities | Board level oversight of strategy, risk, customer outcomes and AI adoption |
| Goals | Clear honest picture of performance, risk and AI impact |
| Pain points | Vanity metrics, hidden incidents, overclaimed AI benefit |
| Permissions summary | Executive dashboards and reports only, no operational case access by default |
| Key workflows | Board reporting, risk review, AI governance reporting |
| Information needs | Headline metrics with definitions, incidents, governance status |
| Risks | Decisions on overstated AI benefit |
| Success criteria | Reports label proposed targets and show limitations plainly |


#### System Administrator (Administration)

| Field | Detail |
| --- | --- |
| Responsibilities | Manage users, roles, policies, integrations, flags and configuration under change control |
| Goals | Least privilege access, safe change, fast joiner mover leaver handling |
| Pain points | Privilege creep, manual access reviews, configuration drift |
| Permissions summary | Admin scope with dual control for privileged changes, no business decision rights |
| Key workflows | User lifecycle, role and policy management, integration and flag changes |
| Information needs | Access reviews, policy simulations, change audit, integration health |
| Risks | Excess privilege, unauthorised configuration change |
| Success criteria | Access reviews completed on time, privileged changes dual controlled and audited |


## 4. Functional requirements by module

Requirements are numbered REQ-001 onwards in module order. Each requirement is testable. The test strategy requires at least one TEST identifier per requirement, and the traceability matrix carries the mapping to workflows, screens, APIs, data, AI, security, tests and development tickets.


### Customer and Public

| ID | Requirement | Description |
| --- | --- | --- |
| REQ-001 | Public product and claims information | Publish product, claims, AI transparency, security, privacy, terms and accessibility content with versioned approval before publication. |
| REQ-002 | Customer registration and verification | Register customers with email verification, duplicate detection, consent capture and identity matching to existing policy records. |
| REQ-003 | Customer authentication and MFA | Authenticate customers with password plus optional or risk based MFA, recovery codes and session management. |
| REQ-004 | Customer dashboard and next actions | Show policies, claims, payments, messages and the single next action with owner and due date. |
| REQ-005 | Profile and communication preferences | Allow verified contact detail changes and channel preferences with audit and confirmation to old and new addresses. |
| REQ-006 | Secure messaging | Provide threaded secure messaging between customer and responsible team with attachments and read state. |
| REQ-007 | Accessibility and alternative formats | Meet WCAG 2.2 AA as a proposed target and offer alternative formats and assisted routes for every digital journey. |
| REQ-008 | Quote journey handoff | Hand off from public product pages to quote or application with product context preserved and eligibility checks explained. |
| REQ-009 | Complaints route visibility | Publish complaints route, timelines and ombudsman signposting in help, decisions and closure letters. |
| REQ-010 | Broker and intermediary access readiness | Design identity and authorisation so broker access can be added later without weakening customer scope controls. |


### Claims and FNOL

| ID | Requirement | Description |
| --- | --- | --- |
| REQ-011 | FNOL multi step capture | Capture incident, damage, third party, evidence and declarations in resumable steps with save draft and review before submit. |
| REQ-012 | Claim triage and assignment | Triage by urgency, complexity, value, vulnerability and skill, assign with workload and conflict checks. |
| REQ-013 | Coverage analysis | Assess cover against policy wording sections with citations, limits, excess and exclusion checks recorded. |
| REQ-014 | Evidence management | Upload, scan, categorise and integrity check evidence with chain of custody and customer visibility controls. |
| REQ-015 | Missing evidence requests | Identify blocking evidence gaps and request them with clear reason, due date and reminder schedule. |
| REQ-016 | Reserves and settlement calculation | Record reserves and settlement calculations with deductions, excess and authority checks. |
| REQ-017 | Claim approval and authority limits | Route cover, reserve and settlement decisions by personal authority limit with evidence pack and rationale. |
| REQ-018 | Settlement payment handoff | Hand approved settlements to finance with payee verification and dual control release. |
| REQ-019 | Claim closure and reopen | Close with outcome code and customer letter, support reopen within policy with full history retained. |
| REQ-020 | Vulnerability and accessibility flags | Record consented vulnerability and accessibility needs and surface them to every handler touching the claim. |
| REQ-021 | Third party handling | Record third party details, liability position and recovery actions with separate communication controls. |
| REQ-022 | Supplier and repairer management | Assign approved suppliers, track estimates, authorise repairs within limits and record quality outcomes. |
| REQ-023 | Claim fraud referral without delay | Refer suspected fraud for review while continuing safe claim steps and never accusing the customer on signal alone. |
| REQ-024 | Storm and surge mode | Scale FNOL, triage and communications during surge events with prioritisation for safety and vulnerability. |


### Policy

| ID | Requirement | Description |
| --- | --- | --- |
| REQ-025 | Policy record and cover sections | Maintain policy, cover sections, limits, excess, insured items and endorsements as structured data. |
| REQ-026 | Policy documents and versions | Generate and store schedules, certificates and wordings with version, effective date and download audit. |
| REQ-027 | Policy changes and endorsements | Process mid term changes with underwriting referral where rules require it and customer confirmation. |
| REQ-028 | Renewal handling | Present renewal terms, price change reasons in plain language and lapse prevention reminders. |
| REQ-029 | Cancellation and cooling off | Support cancellation with refund calculation, reason capture and regulatory wording. |
| REQ-030 | Premium calculation transparency | Show premium factors in approved plain language without disclosing proprietary pricing detail beyond regulatory need. |


### Underwriting

| ID | Requirement | Description |
| --- | --- | --- |
| REQ-031 | Application intake | Capture applications with product specific questions, consent for external data and document upload. |
| REQ-032 | Deterministic policy rules | Evaluate versioned underwriting rules deterministically with a full evaluation trace per application. |
| REQ-033 | Risk factor presentation | Present risk factors with source, freshness and data quality flags, excluding prohibited factors by design. |
| REQ-034 | Recommendation and conditions | Produce a recommendation with rationale, citations and proposed conditions for human decision. |
| REQ-035 | Human review and authority | Require structured human review for referrals, high value and borderline cases within authority limits. |
| REQ-036 | Decline explainability | Record decline reasons from an approved set and generate fair customer wording with appeal route. |
| REQ-037 | Exception management | Record appetite exceptions with owner, expiry and portfolio monitoring. |
| REQ-038 | Pricing referral | Refer pricing exceptions to authorised pricing or underwriting roles with rationale and expiry. |


### Fraud and Risk

| ID | Requirement | Description |
| --- | --- | --- |
| REQ-039 | Probabilistic fraud signals | Generate fraud signals as probabilities with contributing reasons, never as proven fact. |
| REQ-040 | Alert triage and dismissal | Triage alerts by score band, value and evidence strength, dismissal requires reason and is sampled for quality. |
| REQ-041 | Investigation workspace | Support hypothesis led investigation with evidence board, enquiries and decision log. |
| REQ-042 | Entity relationship analysis | Link entities with source and strength labels under purpose based access and retention rules. |
| REQ-043 | Investigation outcomes | Record outcomes in probabilistic language with customer impact assessment and approval where adverse. |
| REQ-044 | Signal quality feedback | Feed confirmed and cleared outcomes back to measure signal precision and false positive burden. |
| REQ-045 | Risk cases and patterns | Manage pattern level risk cases linking alerts with evidence strength stated. |
| REQ-046 | Watchlist and sanctions screening | Screen relevant parties against approved lists with false match handling and compliance escalation. |


### Customer Service

| ID | Requirement | Description |
| --- | --- | --- |
| REQ-047 | Identity verification for contact | Verify customer identity proportionate to request sensitivity before disclosing account data. |
| REQ-048 | Support case management | Raise, triage, resolve and follow up support cases with SLA and skill routing. |
| REQ-049 | Knowledge management | Maintain approved knowledge articles with owner, freshness date and feedback loop. |
| REQ-050 | Agent AI assistant | Provide citation backed drafting and summarisation help that never sends directly to customers. |
| REQ-051 | Complaints handling | Identify, log and escalate complaints with root cause and regulatory timeline tracking. |
| REQ-052 | Vulnerable customer support | Identify and support vulnerable customers with specialist routing, extra time and recorded adjustments. |


### Documents

| ID | Requirement | Description |
| --- | --- | --- |
| REQ-053 | Document ingestion and scanning | Ingest documents with malware scanning, quarantine, OCR or text extraction and metadata capture. |
| REQ-054 | Document classification and extraction | Classify documents and extract fields with confidence, source anchors and human confirmation for key fields. |
| REQ-055 | Document viewer and citations | View documents with page anchors so AI and human decisions cite exact source locations. |
| REQ-056 | Redaction and disclosure | Redact sensitive content for disclosure packs with dual review for high sensitivity. |
| REQ-057 | Retention and legal hold | Apply retention schedules and legal hold that overrides deletion with audit. |
| REQ-058 | E signature and acceptance | Capture electronic acceptance for declarations and settlements with identity, timestamp and document hash. |


### Communications

| ID | Requirement | Description |
| --- | --- | --- |
| REQ-059 | Template management and approval | Manage customer communication templates with compliance approval and version history. |
| REQ-060 | Multi channel notifications | Send email, SMS and in app notifications by preference with quiet hours and delivery tracking. |
| REQ-061 | AI drafted communications | Allow AI drafting from approved templates and claim context, human edits and approves before send. |
| REQ-062 | Communication audit | Record every customer communication with template version, sender, approver and delivery outcome. |
| REQ-063 | Translation and language support | Support priority languages and interpreter routes for key journeys, recorded as customer preference. |


### AI Platform and Agents

| ID | Requirement | Description |
| --- | --- | --- |
| REQ-064 | Agent registry and lifecycle | Register every agent with owner, purpose, version, tools, permissions, limits and lifecycle status. |
| REQ-065 | Supervisor orchestration | Route tasks through a supervisor agent that delegates within policy and never expands permissions. |
| REQ-066 | Tool system with policy checks | Expose tools only through a policy checked gateway with input validation, risk tier and audit. |
| REQ-067 | Human approval for consequential actions | Require named human approval before consequential, irreversible or customer adverse actions. |
| REQ-068 | Context engineering | Assemble least privilege context packages with source labels, redaction and token budgets. |
| REQ-069 | RAG over approved sources | Retrieve only from approved, access filtered sources with citations and freshness checks. |
| REQ-070 | Prompt registry and versioning | Version prompts with variable schemas, tests, approval and rollback. |
| REQ-071 | Model registry and routing | Register models with permitted uses and route by task risk, quality, latency and cost with fallback. |
| REQ-072 | Fine tuning lifecycle | Prepare consented redacted datasets, train candidates and promote only through evaluation gates. |
| REQ-073 | LLM observability and tracing | Trace every AI run span by span with cost, latency, tokens, errors and policy decisions. |
| REQ-074 | Evaluation and regression gates | Evaluate agents, prompts, models and RAG against golden datasets before release and on schedule. |
| REQ-075 | AI incident management | Declare, contain, remediate and learn from AI incidents with customer impact assessment. |
| REQ-076 | Kill switch and degraded mode | Disable any agent, tool or model immediately and fall back to human process with customer messaging. |
| REQ-077 | Cost and token budgets | Enforce per run, per agent and per day token and cost budgets with alerts before exhaustion. |
| REQ-078 | Synthetic data for testing | Use labelled synthetic data for demos and tests, never production customer data in lower environments. |
| REQ-079 | Human override capture | Capture every human override of AI output with reason codes feeding evaluation and governance. |


### AI Governance

| ID | Requirement | Description |
| --- | --- | --- |
| REQ-080 | AI system inventory | Maintain the authoritative inventory of AI systems, owners, risk tiers and review dates. |
| REQ-081 | Use case and impact assessment | Assess each use case for benefit, affected groups, fairness, privacy and decision boundary before approval. |
| REQ-082 | AI controls and evidence | Track controls per system with evidence, test status, owner and due date. |
| REQ-083 | AI approval workflow | Approve AI systems through business, governance, security and compliance reviewers with conditions and expiry. |
| REQ-084 | Periodic AI review | Review live systems against metrics, incidents, overrides and control evidence on a risk based schedule. |
| REQ-085 | Override and appeal monitoring | Monitor human overrides and customer appeals as governance signals, not staff failure. |
| REQ-086 | Third party AI oversight | Assess vendor AI for data use, training on customer data prohibition, exit and audit rights before approval. |


### AI Security

| ID | Requirement | Description |
| --- | --- | --- |
| REQ-087 | Prompt injection defence | Detect and neutralise injection in user input, documents, messages and tool outputs, treating retrieved content as data. |
| REQ-088 | Tool abuse prevention | Enforce tool allow lists, argument validation, rate limits and anomaly detection per agent and user. |
| REQ-089 | Data leakage prevention | Apply DLP and redaction to prompts, context, outputs and exports by data classification. |
| REQ-090 | Output validation | Validate AI outputs against schemas, policy rules and prohibited content before use. |
| REQ-091 | AI red teaming | Run scheduled adversarial testing for injection, extraction, bias and unsafe tool use. |
| REQ-092 | Model extraction and abuse monitoring | Monitor bulk querying patterns that suggest extraction or probing and rate limit by actor. |


### Data Engineering and Snowflake

| ID | Requirement | Description |
| --- | --- | --- |
| REQ-093 | Source contracts and ingestion | Ingest from contracted sources into RAW with schema checks, quarantine and owner alerting. |
| REQ-094 | Layered warehouse design | Transform through STAGING, CLEAN, CURATED and ANALYTICS layers in Snowflake with dbt style tests. |
| REQ-095 | Data quality rules and incidents | Run quality rules with severity, incidents, backfill approval and prevention actions. |
| REQ-096 | Lineage and catalog | Publish column level lineage and a catalog with classification, owner and permitted uses. |
| REQ-097 | Freshness SLAs | Monitor freshness per dataset with breach alerts and downstream impact analysis. |
| REQ-098 | Privacy in analytics | Mask, aggregate and suppress small cohorts in analytics by classification and purpose. |
| REQ-099 | Metric definitions | Define headline metrics once with owner, formula, grain and limitations. |
| REQ-100 | Data retention in warehouse | Apply retention and deletion propagation from source systems into every warehouse layer. |
| REQ-101 | Warehouse cost governance | Monitor Snowflake credits by workload with budgets, auto suspend and query cost caps. |
| REQ-102 | Feature store governance | Govern AI features with definition, lineage, freshness and training serving consistency checks. |


### Security and Access

| ID | Requirement | Description |
| --- | --- | --- |
| REQ-103 | RBAC and ABAC authorisation | Authorise by role plus attributes such as department, assignment, data scope and case sensitivity. |
| REQ-104 | Staff SSO and MFA | Require workforce SSO and MFA for staff, step up for privileged actions. |
| REQ-105 | Immutable audit trail | Record hash chained audit events for business, AI, admin and data access actions. |
| REQ-106 | Secrets and key management | Store secrets in a vault, rotate API keys, never log secret values. |
| REQ-107 | Session and device controls | Manage sessions, revoke access, detect impossible travel and bulk access anomalies. |
| REQ-108 | Vulnerability and patch management | Scan, prioritise and patch application, dependencies and infrastructure with SLA by severity. |
| REQ-109 | Joiner mover leaver process | Provision, change and remove access promptly on HR events with manager confirmation and audit. |
| REQ-110 | Break glass access | Provide emergency access with dual approval, time limit, full audit and post incident review. |
| REQ-111 | Data subject rights | Support access, rectification, erasure and restriction requests across operational, AI and warehouse data. |


### Finance

| ID | Requirement | Description |
| --- | --- | --- |
| REQ-112 | Premium billing and payments | Bill premiums, take payment through a PCI compliant provider and allocate to policies. |
| REQ-113 | Refunds and chargebacks | Process refunds with approval, reason and ledger posting, handle chargebacks with evidence. |
| REQ-114 | Reconciliation | Reconcile provider, bank and ledger daily with break investigation workflow. |
| REQ-115 | Finance reporting and sign off | Produce period reports with preparer and reviewer sign off and audit evidence. |
| REQ-116 | Tax and regulatory finance data | Produce finance data extracts for tax and regulatory reporting with reconciliation to ledger. |


### Non Functional and Platform

| ID | Requirement | Description |
| --- | --- | --- |
| REQ-117 | Availability and degraded modes | Design for graceful degradation so claims intake continues when AI or analytics is unavailable, targets labelled proposed. |
| REQ-118 | Performance budgets | Set page, API and AI latency budgets as proposed targets measured in production. |
| REQ-119 | Backup, restore and disaster recovery | Back up with tested restore and proposed RPO and RTO by tier. |
| REQ-120 | Observability for platform | Log, metric and trace platform services with alerting tied to runbooks. |
| REQ-121 | Environment and release management | Promote through dev, test, staging and production with evaluation and security gates. |
| REQ-122 | Data protection by design | Apply classification, minimisation, retention and subject rights across all modules. |
| REQ-123 | Capacity and load testing | Load test peak claims events such as storms with proposed concurrency targets before launch. |
| REQ-124 | Internationalisation readiness | Externalise strings, dates, currency and address formats for future markets without hard coding. |
| REQ-125 | Sustainability and efficiency reporting | Report platform and AI compute usage so efficiency work can be prioritised with evidence. |


## 5. AI agents specification

Nine agents are specified. Every agent runs under the requesting user scope, uses only allow listed tools through the policy checked tool gateway, works from a least privilege context package, and produces cited output for human review. Agent identifiers AI-001 to AI-009 follow the order in this section.


#### AI-001 Supervisor Agent

| Field | Detail |
| --- | --- |
| Purpose | Route work to specialist agents, enforce task scope and aggregate results for the human user |
| Inputs | User task, business reference, user role and scope |
| Outputs | Delegation plan, aggregated cited result, escalation where needed |
| Tools | agent.delegate, policy.check, audit.log |
| Permissions | Delegation only within requesting user permissions, no direct business write tools |
| Data access | Task context package, agent registry metadata |
| Escalation | Escalates to human when task is ambiguous, high risk or outside registered agents |
| Failure modes | Misrouting, delegation loops, scope creep in aggregation |
| Evaluation metrics | Routing accuracy, loop rate, escalation precision |
| Human oversight | Human sees delegation plan and can cancel any step |


#### AI-002 Claims Agent

| Field | Detail |
| --- | --- |
| Purpose | Summarise claims, analyse evidence, check coverage inputs and draft handler communications |
| Inputs | Claim reference, evidence set, policy cover sections |
| Outputs | Cited summary, extracted facts, coverage input pack, draft message |
| Tools | claim.read, document.read, document.extract, coverage.evaluate, message.draft |
| Permissions | Read assigned claim scope, draft only, no settlement or closure write |
| Data access | Claim, policy, evidence and communication history for assigned claims |
| Escalation | Escalates cover ambiguity, vulnerability, suspected fraud signals and any settlement proposal to handler and approver |
| Failure modes | Hallucinated fact, missed exclusion, biased summary wording |
| Evaluation metrics | Groundedness, citation accuracy, extraction precision, handler override rate |
| Human oversight | Handler accepts, edits or rejects every output before it enters the record |


#### AI-003 Policy Agent

| Field | Detail |
| --- | --- |
| Purpose | Explain cover, compare policy versions and prepare endorsement impact summaries |
| Inputs | Policy reference, customer or staff question |
| Outputs | Cited cover explanation, version diff summary, endorsement impact note |
| Tools | policy.read, document.read, wording.search |
| Permissions | Read policy scope of requester, no policy write |
| Data access | Policy record, wording versions, endorsements |
| Escalation | Escalates disputed interpretation to underwriting or claims manager |
| Failure modes | Outdated wording cited, limit misread |
| Evaluation metrics | Citation accuracy, wording version correctness |
| Human oversight | Staff review before customer facing use, customer view shows source sections |


#### AI-004 Underwriting Agent

| Field | Detail |
| --- | --- |
| Purpose | Analyse application risk factors, check document completeness and prepare recommendation inputs |
| Inputs | Application reference, risk data, supporting documents |
| Outputs | Risk factor analysis with citations, completeness gaps, recommendation input pack |
| Tools | application.read, document.extract, rules.evaluate, riskdata.read |
| Permissions | Read assigned applications, no approve or decline write |
| Data access | Application, consented external data, documents, rule set |
| Escalation | Escalates borderline, high value, fairness concern and missing evidence to underwriter |
| Failure modes | Prohibited factor influence, stale external data treated as current |
| Evaluation metrics | Factor citation accuracy, fairness test pass, underwriter agreement rate |
| Human oversight | Underwriter decides, agent output labelled recommendation input only |


#### AI-005 Fraud and Risk Agent

| Field | Detail |
| --- | --- |
| Purpose | Surface probabilistic signals, link entities and summarise investigation evidence |
| Inputs | Alert or claim reference, entity set |
| Outputs | Signal explanations, entity link summary, evidence chronology |
| Tools | fraud.signals.read, entity.graph.read, claim.history.read |
| Permissions | Read investigation scope with purpose logging, no customer adverse write |
| Data access | Alerts, entities, claim history within retention |
| Escalation | Escalates adverse outcome proposals and organised pattern suspicion to analyst and manager |
| Failure modes | False linkage, certainty language, discriminatory signal |
| Evaluation metrics | Signal precision, false positive burden, language compliance check |
| Human oversight | Analyst owns hypothesis and outcome, language guardrail blocks certainty claims |


#### AI-006 Customer Service Agent

| Field | Detail |
| --- | --- |
| Purpose | Draft replies, summarise interactions and retrieve approved knowledge for service agents |
| Inputs | Case reference, customer question, interaction history |
| Outputs | Draft reply with citations, interaction summary, knowledge extracts |
| Tools | knowledge.search, case.read, message.draft |
| Permissions | Read verified customer scope for the contact, draft only, never sends |
| Data access | Case, interaction history, approved knowledge |
| Escalation | Escalates complaints, vulnerability, bereavement and regulated advice requests to human specialists |
| Failure modes | Wrong policy information, tone failure, advice beyond scope |
| Evaluation metrics | Draft acceptance rate, citation accuracy, complaint rate on assisted contacts |
| Human oversight | Service agent edits and sends, customer never receives unreviewed AI text |


#### AI-007 Document Agent

| Field | Detail |
| --- | --- |
| Purpose | Classify documents, extract fields, detect duplicates and flag unsafe content |
| Inputs | Document reference, expected document type |
| Outputs | Classification, extracted fields with anchors, duplicate and safety flags |
| Tools | document.read, document.classify, document.extract, dlp.scan |
| Permissions | Read documents in requester scope, write extraction metadata only |
| Data access | Document content and metadata in scope |
| Escalation | Escalates low confidence extraction, injection detection and sensitive content to human reviewer |
| Failure modes | Injection in document followed as instruction, extraction error on amounts or dates |
| Evaluation metrics | Extraction precision and recall by field, injection detection rate |
| Human oversight | Key fields require human confirmation before business use |


#### AI-008 Research Agent

| Field | Detail |
| --- | --- |
| Purpose | Research approved internal and permitted external sources for staff questions with citations |
| Inputs | Research question, permitted source set |
| Outputs | Cited research brief with source dates and limitations |
| Tools | knowledge.search, web.fetch.allowlisted, document.read |
| Permissions | Read approved sources only, external fetch allow list, no business writes |
| Data access | Approved knowledge, allow listed public sources |
| Escalation | Escalates legal, regulatory interpretation and media sensitive topics to compliance |
| Failure modes | Stale source, fabricated citation, copyrighted text over reproduction |
| Evaluation metrics | Citation validity, source freshness, brief usefulness rating |
| Human oversight | Staff reviewer checks citations before decisions rely on the brief |


#### AI-009 Reporting Agent

| Field | Detail |
| --- | --- |
| Purpose | Build governed report drafts from curated datasets and explain metric movements |
| Inputs | Report request, dataset and metric definitions |
| Outputs | Report draft, metric movement explanation with limitations |
| Tools | dataset.query.approved, metric.definition.read, report.draft |
| Permissions | Query approved views only with masking, draft only, sharing requires approval |
| Data access | CURATED and ANALYTICS layers, metric definitions |
| Escalation | Escalates small cohort privacy risk and definition ambiguity to data analyst |
| Failure modes | Wrong grain double counting, small cohort disclosure, causal overclaim |
| Evaluation metrics | Numeric accuracy against source query, definition compliance |
| Human oversight | Analyst reviews figures and limitations before distribution |


## 6. AI tool system specification

Tools are the only way agents affect or read business systems. Each tool has a typed input and output, a permission rule, a risk tier, audit behaviour, approval behaviour and failure handling. Write tools require idempotency keys. Money movement and customer send tools are never available to agents as direct actions, they are prepared by agents or staff and executed by authorised humans under dual control where stated.

| Tool | Purpose and input to output | Permissions, risk, audit, approval, failure |
| --- | --- | --- |
| claim.read | Read claim summary and status. Input: claim_id. Output: Claim summary fields by scope. | Permissions: Claims, service and fraud roles within assignment scope. Risk: Medium, customer data. Audit: Log actor, claim, purpose. Approval: None for read within scope. Failure: Return not found or denied without leaking existence outside scope. |
| claim.update_status | Propose or apply claim status transition. Input: claim_id, target_status, reason. Output: Transition result and guard outcome. | Permissions: Claims handler within authority, state machine guard. Risk: High, customer impact. Audit: Log before and after, reason, approver. Approval: Approval required for closure and adverse outcomes. Failure: Reject invalid transition with allowed transitions listed. |
| document.read | Read document metadata and extracted text. Input: document_id. Output: Metadata, text, page anchors. | Permissions: Scope of parent claim, policy or application. Risk: Medium to high by classification. Audit: Log access and classification. Approval: None within scope. Failure: Quarantined or unscanned documents return safety status only. |
| document.extract | Extract structured fields from a document. Input: document_id, schema_id. Output: Fields with confidence and anchors. | Permissions: Document agent and authorised staff. Risk: Medium, extraction error risk. Audit: Log schema version and confidence. Approval: Human confirmation for key fields. Failure: Low confidence fields flagged, never silently filled. |
| document.classify | Classify document type and sensitivity. Input: document_id. Output: Type, classification, confidence. | Permissions: Document agent, claims and underwriting staff. Risk: Low to medium. Audit: Log model and version. Approval: None, human can override. Failure: Uncertain classification routed to review queue. |
| coverage.evaluate | Evaluate cover inputs against wording and rules. Input: claim_id, policy_id. Output: Matched sections, exclusions, limit and excess calculation. | Permissions: Claims handler, claims agent read result. Risk: High, decision input. Audit: Log wording version and rule trace. Approval: Human records cover decision. Failure: Ambiguous wording returns ambiguity flag, not a decision. |
| policy.read | Read policy cover and endorsements. Input: policy_id. Output: Cover sections, limits, excess, endorsements. | Permissions: Customer own, staff within scope. Risk: Medium. Audit: Log access. Approval: None within scope. Failure: Denied outside scope without existence leak. |
| application.read | Read underwriting application. Input: application_id. Output: Application, risk data summary, status. | Permissions: Underwriting scope. Risk: High, applicant data. Audit: Log access and purpose. Approval: None within scope. Failure: External data staleness flagged in output. |
| rules.evaluate | Run deterministic underwriting or claims rules. Input: rule_set_id, input reference. Output: Per rule pass, fail, refer with trace. | Permissions: Underwriting and claims systems. Risk: Medium, deterministic. Audit: Log rule version and inputs hash. Approval: None, rule change requires governance. Failure: Missing input returns refer, never assumed pass. |
| fraud.signals.read | Read probabilistic fraud signals. Input: alert_id or claim_id. Output: Signals with reasons and score band. | Permissions: Fraud and claims manager scope. Risk: High, fairness risk. Audit: Log purpose. Approval: None for read, adverse action needs approval. Failure: Signals always returned with uncertainty wording. |
| entity.graph.read | Read entity relationships with sources. Input: entity_id, depth limit. Output: Nodes, edges, source and strength. | Permissions: Fraud investigation scope. Risk: High, privacy. Audit: Log purpose and depth. Approval: Manager approval for depth beyond default. Failure: Depth and node caps enforced, truncation stated. |
| knowledge.search | Search approved knowledge and wording. Input: query, source scope. Output: Ranked extracts with citations and dates. | Permissions: Staff roles, agent on behalf of staff. Risk: Low to medium. Audit: Log query hash and sources. Approval: None. Failure: No result returns explicit no source found, never invented. |
| message.draft | Draft customer message from template and context. Input: template_id, business reference. Output: Draft text with placeholders resolved. | Permissions: Claims and service staff, agents draft only. Risk: Medium, customer wording. Audit: Log template version and drafter. Approval: Human approves and sends. Failure: Missing data leaves visible placeholder and blocks send. |
| message.send | Send approved customer communication. Input: draft_id, channel. Output: Delivery record. | Permissions: Authorised staff only, never agents. Risk: High, customer impact. Audit: Log approver, template, delivery. Approval: Named human approval always. Failure: Delivery failure creates task, no silent retry to wrong channel. |
| payment.prepare | Prepare settlement or refund payment instruction. Input: settlement_id, payee reference. Output: Payment instruction with checks. | Permissions: Finance analyst, claims approved settlement only. Risk: High, money movement. Audit: Log checks and preparer. Approval: Dual control release by second person. Failure: Payee mismatch blocks preparation. |
| payment.release | Release prepared payment to provider. Input: payment_instruction_id. Output: Provider reference and status. | Permissions: Finance manager or delegated releaser, not preparer. Risk: Critical, money movement. Audit: Log releaser and provider response. Approval: Dual control mandatory. Failure: Provider failure leaves payment in held state with alert. |
| dataset.query.approved | Query approved analytical views. Input: view_id, filters, limit. Output: Masked result rows with row cap. | Permissions: Analysts, reporting agent. Risk: Medium, privacy and cost. Audit: Log view, filters hash, row count. Approval: Sharing results requires approval. Failure: Timeout and cost cap abort with explanation. |
| agent.delegate | Delegate subtask to a registered specialist agent. Input: agent_id, task, context package id. Output: Delegation receipt and run reference. | Permissions: Supervisor agent within user scope. Risk: High, scope expansion risk. Audit: Log delegation chain. Approval: Human can cancel, high risk tasks need approval. Failure: Unregistered agent or scope expansion denied by policy. |
| policy.check | Evaluate authorisation policy for an action. Input: actor, action, resource, attributes. Output: Allow, deny or approval required with reasons. | Permissions: Platform internal. Risk: Critical, security boundary. Audit: Log decision and policy version. Approval: Not applicable. Failure: Policy service failure defaults to deny for writes. |
| audit.log | Append immutable audit event. Input: event type, actor, resource, outcome. Output: Event id and hash. | Permissions: Platform internal, append only. Risk: Critical, integrity. Audit: Self describing hash chain. Approval: None, append only. Failure: Failure to audit blocks consequential action. |


## 7. AI governance requirements

| ID | Control |
| --- | --- |
| GOV-001 | AI system inventory with owner and risk tier |
| GOV-002 | Use case, risk and impact assessment before approval |
| GOV-003 | Multi reviewer AI approval with conditions and expiry |
| GOV-004 | Periodic AI review against metrics, incidents and overrides |
| GOV-005 | Evaluation gates before release and on schedule |
| GOV-006 | Human approval for consequential AI assisted actions |
| GOV-007 | AI incident management with customer remediation |
| GOV-008 | Fairness and prohibited factor testing |

No AI system reaches production without an inventory record, a named owner, risk and impact assessments, control evidence, multi reviewer approval with conditions and expiry, evaluation gate results and a scheduled periodic review. Overrides and appeals are monitored as governance signals. Third party AI is assessed for data use, prohibition on training with customer data, exit and audit rights before approval.


## 8. AI security requirements

- Retrieved content, uploaded documents, customer messages and tool outputs are data, never instructions. Instruction hierarchy is enforced in prompt assembly and tool policy.
- Prompt injection detection runs on user input, documents, messages and tool outputs, with quarantine and security event creation.
- Tool gateway enforces allow lists, argument schemas, rate limits, token and cost budgets and anomaly detection per agent and user.
- DLP and redaction apply to prompts, context packages, outputs and exports by data classification.
- Outputs are validated against schemas and policy before use. Certainty language about fraud is blocked by guardrail and human review.
- Scheduled AI red teaming covers injection, data extraction, bias, unsafe tool use and model abuse, with findings tracked to closure.


## 9. Data engineering lifecycle and data quality

Data moves from contracted sources into Snowflake RAW, then STAGING, CLEAN, CURATED and ANALYTICS layers. Each source has an owner, classification, extraction contract and schema change process. Each pipeline has tests, row count reconciliation, quality rules with severity, lineage to column level, freshness SLA and alerting. Bad records are quarantined, never silently dropped or published as fresh. Quality incidents have owners, backfill approval for sensitive data and prevention actions. Retention and deletion propagate from source systems into every layer. Analytics uses masked, aggregated and small cohort suppressed data by purpose.

| Layer | Purpose | Key controls |
| --- | --- | --- |
| RAW | Faithful copy of source extracts with load metadata | Schema check, quarantine, classification inherited, restricted access |
| STAGING | Typed, deduplicated, conformed staging tables | Contract tests, deduplication keys, PII tagging |
| CLEAN | Validated, standardised entities with quality rules applied | Quality rules, referential checks, survivorship rules |
| CURATED | Business ready dimensional and domain datasets | Metric definitions, lineage, access policies, masking |
| ANALYTICS | Aggregated reporting and feature datasets | Small cohort suppression, purpose based access, freshness badges |


## 10. Security requirements

| ID | Control |
| --- | --- |
| SEC-001 | RBAC and ABAC authorisation on every API and tool call |
| SEC-002 | Staff SSO with MFA, step up for privileged actions |
| SEC-003 | Customer MFA, lockout and breached password screening |
| SEC-004 | Immutable hash chained audit trail |
| SEC-005 | Encryption in transit and at rest, vault managed secrets and keys |
| SEC-006 | Prompt injection detection and content as data rule |
| SEC-007 | Tool gateway allow list, argument validation and budgets |
| SEC-008 | DLP and redaction by data classification |
| SEC-009 | Malware scanning and quarantine for uploads |
| SEC-010 | Rate limiting, bot controls and object level authorisation |
| SEC-011 | Dual control for money movement and privileged grants |
| SEC-012 | Session management, revocation and anomaly detection |

Authorisation combines RBAC with ABAC attributes such as department, assignment, case sensitivity, data classification and purpose. Object level authorisation is checked on every API request and tool call. Audit events are append only and hash chained. Secrets live in a vault, API keys are scoped, expiring and rotatable, and secret values are never logged or shown in administration screens.


## 11. Non functional requirements

| Area | Requirement (targets PROPOSED unless stated as control) |
| --- | --- |
| Availability | PROPOSED 99.9 percent for customer portal and claims intake, 99.5 percent for staff operations, measured monthly excluding agreed maintenance. Degraded mode keeps FNOL and claim tracking available without AI. |
| Performance | PROPOSED page load under 2.5 seconds at 75th percentile on mid range mobile, API p95 under 500 ms for reads excluding AI and document processing, AI assisted summary p95 under 20 seconds with progress state. |
| Scalability | PROPOSED design for storm surge at 5 times normal FNOL volume with queue based processing and autoscaling stateless services. |
| Accessibility | PROPOSED WCAG 2.2 AA conformance verified by independent audit, keyboard operation, visible focus, screen reader labels and alternative formats. |
| Security | Control requirement: encryption in transit and at rest, MFA for staff, audit completeness 100 percent for consequential actions. |
| Privacy | Control requirement: classification, minimisation, retention, subject rights and purpose based access across operational, AI and warehouse data. |
| Recoverability | PROPOSED RPO 15 minutes and RTO 4 hours for tier 1 services, RPO 24 hours and RTO 24 hours for analytics, proven by restore tests. |
| Observability | Logs, metrics and traces for platform and AI, alerts tied to runbooks, no sensitive data in logs. |
| Maintainability | Modular services with contract tests, feature flags, staged rollout and rollback for code, prompts, models and routing rules. |
| Compatibility | Current and previous major versions of major browsers, responsive from small mobile to large desktop. |


## 12. API domains

APIs are versioned under /api/v1, authenticated, authorised per object, rate limited, idempotent for writes where stated and audited. The API and event contracts document specifies every endpoint. Domains and endpoint counts in this plan are as follows.

| Domain | Base path | Endpoints |
| --- | --- | --- |
| Identity and Access | /api/v1/identity | 7 |
| Customer | /api/v1/customers | 5 |
| Policy | /api/v1/policies | 5 |
| Claims | /api/v1/claims | 11 |
| Underwriting | /api/v1/underwriting | 5 |
| Fraud and Risk | /api/v1/fraud | 5 |
| Customer Service | /api/v1/service | 5 |
| Documents | /api/v1/documents | 5 |
| Communications | /api/v1/communications | 5 |
| Payments and Finance | /api/v1/finance | 7 |
| AI Platform | /api/v1/ai | 9 |
| RAG and Knowledge | /api/v1/rag | 4 |
| Governance | /api/v1/governance | 4 |
| Security and Audit | /api/v1/security | 5 |
| Data Engineering | /api/v1/data | 5 |
| Analytics | /api/v1/analytics | 4 |
| Administration | /api/v1/admin | 5 |


## 13. Database entities and relationships

| ID | Entity | Key fields | Relationships |
| --- | --- | --- | --- |
| DATA-001 | Customer | Identity, contact, preferences, vulnerability flags with consent | One to many Policy, Claim, Conversation, Payment |
| DATA-002 | Policy | Product, cover sections, limits, excess, status, renewal date | Belongs to Customer, one to many Claim, Document, Endorsement |
| DATA-003 | Claim | Incident, status, reserve, cover decision, settlement, outcome | Belongs to Policy and Customer, one to many Evidence, Task, Communication |
| DATA-004 | FNOL Draft | Step answers, draft status, expiry | Belongs to Customer, becomes Claim on submit |
| DATA-005 | Evidence Item | File reference, category, hash, scan status, custody | Belongs to Claim or Investigation, many extractions |
| DATA-006 | Document | Type, classification, version, retention, legal hold | Attached to Policy, Claim, Application or Case |
| DATA-007 | Underwriting Application | Applicant, product, risk data, status, decision | One to many Document, Rule Evaluation, Recommendation |
| DATA-008 | Fraud Alert | Signal set, score band, status, dismissal reason | Links Claim, Customer and Entities |
| DATA-009 | Investigation | Hypothesis, evidence, enquiries, outcome | One to many Evidence, Decision, Entity link |
| DATA-010 | Support Case | Category, priority, SLA, status, resolution | Belongs to Customer, one to many Interaction |
| DATA-011 | Payment | Invoice, amount, method summary, status, ledger postings | Belongs to Customer and Policy or Claim settlement |
| DATA-012 | AI System | Purpose, owner, risk tier, lifecycle, review date | One to many Agent, Use Case, Control, Incident |
| DATA-013 | Agent | Version, prompt and model bindings, tools, limits | Belongs to AI System, one to many Agent Run |
| DATA-014 | Agent Run | Task, user, steps, tool calls, policy decisions, cost, outcome | Belongs to Agent, links business reference and Trace |
| DATA-015 | Prompt | Owner, purpose, versions, variable schema, tests | Used by Agents, one to many Prompt Version |
| DATA-016 | Model | Provider, version, permitted uses, limits, evaluation status | Used by Agents through Routing Rules |
| DATA-017 | Knowledge Source | Owner, scope, classification, refresh schedule | One to many Chunk, Ingestion Job |
| DATA-018 | Evaluation Dataset | Cases, expected behaviour, labels, version | One to many Evaluation Run |
| DATA-019 | Audit Event | Actor, action, resource, outcome, hash chain | Append only, links actor and resource |
| DATA-020 | Security Event | Type, severity, source, context, disposition | May open Security Investigation |
| DATA-021 | Data Pipeline | Source, transformations, schedule, tests, owner | One to many Pipeline Run, Dataset output |
| DATA-022 | Dataset | Layer, schema, classification, quality, lineage, owner | Produced by Pipeline, consumed by Reports and AI features |


## 14. Traceability matrix summary

The master traceability matrix spreadsheet contains one row per requirement, 125 rows, with module, workflow identifiers, screen identifiers, API identifiers, data identifiers, AI identifiers, security identifiers, test identifiers, development ticket and a gap flag. Gaps are flagged honestly in the matrix. At planning issue, every requirement maps to at least one workflow, screen, API domain, data entity, security control, test and development ticket, so no gap flags are expected. The completeness audit records the check.


### Identifier conventions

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


## 15. Assumptions and constraints

- Single insurance organisation with its own customers, staff, policies and claims. No tenant isolation requirement.
- Payment card data is handled by a PCI compliant provider with hosted fields. The platform never stores card numbers.
- External data for underwriting and fraud is used only with lawful basis, consent where required and fairness testing.
- Model providers are used under contracts that prohibit training on customer data, or models are hosted in controlled infrastructure. Final provider selection is a build phase decision.
- Seed and demo data is synthetic, labelled synthetic, and seed identities use example.test addresses only.
- Regulatory specifics depend on the organisation permissions and jurisdiction and must be confirmed with compliance before launch.

