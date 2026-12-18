# User Research: Desk Research and Hypotheses

Clearly labelled hypotheses to validate. No interviews were conducted for this plan and no statistics are presented as findings.

InsureAI Enterprise planning pack. This document is a plan for a single insurance organisation. It does not claim that any system is built, deployed or in production. Targets are labelled PROPOSED where they are proposals. Example data is synthetic and seed identities use example.test addresses only.


## Status and honesty statement

This document is desk research and hypotheses only. No user interviews, surveys, usability tests or field studies were conducted for this planning pack. No invented statistics are presented as findings. Every pain point, workflow description and opportunity in this document is a hypothesis derived from the product scope, common insurance operations patterns and the persona definitions in the system requirements specification. Each hypothesis must be validated with real users, operational data and compliance review before it drives build priority. Where this document says users need or want something, read it as a hypothesis to test, not as evidence.


### Research questions to validate first

1. Can customers complete FNOL for the top claim types without help, and where do they abandon or make errors?
2. Do handlers trust cited AI summaries, and does citation following change decision quality or only speed?
3. Which fraud signals do analysts find actionable, and what false positive burden is acceptable to operations and customers?
4. What evidence do underwriters actually use for referral decisions, and what external data do they distrust?
5. Which metrics do executives act on, and which current reports are ignored or disputed?
6. Where does identity verification fail for legitimate customers, including vulnerable customers?
7. What accessibility barriers exist in current journeys for screen reader, keyboard and low vision users?
8. How do service agents recover when knowledge articles are wrong or stale?


### Proposed validation methods

| Method | Participants (proposed) | What it would prove or disprove |
| --- | --- | --- |
| Moderated usability testing of FNOL prototype | Customers across claim types and accessibility needs, sample size to be agreed with research lead | Completion, error points, comprehension of excess and declarations |
| Handler workflow observation and diary study | Claims handlers and managers across complexity bands | Real queue behaviour, document hunting time, approval pack effort |
| Underwriter case review sessions | Underwriters and senior reviewers | Decision evidence, rule trust, decline wording quality |
| Fraud analyst alert review | Fraud and risk analysts | Signal usefulness, language safety, investigation evidence needs |
| AI output evaluation with staff raters | Handlers, underwriters, service agents rating blinded outputs | Groundedness perception, override reasons, drafting usefulness |
| Accessibility audit and assistive technology testing | Independent auditor plus users of assistive technology | WCAG conformance and real task completion |
| Operational data baseline | Claims, service, underwriting and finance data owners | Baselines for every proposed objective target |


## Customers

*Hypotheses for validation, not research findings.*

| Field | Detail |
| --- | --- |
| Goals (hypothesis) | Understand cover, protect family and property, claim without stress, know what happens next |
| Jobs to be done (hypothesis) | Buy and renew cover with confidence, report a claim in one sitting, track progress without calling, prove loss with photos and receipts |
| Pain points (hypothesis) | Policy jargon, excess surprises, repeating the same story to different handlers, uploading evidence that disappears, silence after FNOL |
| Current workflow (assumed, to verify) | Phone first claims, paper documents, call centre queues, email attachments with no confirmation |
| Desired workflow (hypothesis) | Guided FNOL with save and return, evidence checklist by claim type, status with next action and owner, secure messaging in context |
| Information needs (hypothesis) | Cover and excess in plain language, claim status, decision reasons, payment dates, who to contact |
| Risks | Digital exclusion, vulnerability, bereavement and injury contexts, account takeover, distress during claim |
| Opportunities (hypothesis) | Assisted digital routes, proactive updates, evidence reuse, plain language decisions with appeal route |
| Success criteria to baseline | FNOL completion without help, status understood, no repeated evidence requests, complaints per claim falling |


#### Journey map (hypothesis)

| Stage | Goal | Pain hypothesis | Design response | Measure |
| --- | --- | --- | --- | --- |
| Trigger and entry | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Policy jargon may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Understand and prepare | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Policy jargon may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Core task | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Policy jargon may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Decision or outcome | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Policy jargon may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Follow up and trust | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Policy jargon may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |


## Claims handlers and managers

*Hypotheses for validation, not research findings.*

| Field | Detail |
| --- | --- |
| Goals (hypothesis) | Decide claims fairly and quickly, manage workload and authority, keep customers informed |
| Jobs to be done (hypothesis) | Triage the right claim next, assess cover from wording fast, gather complete evidence once, settle within authority |
| Pain points (hypothesis) | Document hunting, unclear wording, chasing evidence, approval packs assembled by hand, caseload spikes after storms |
| Current workflow (assumed, to verify) | Email and document stores, spreadsheets for queues, manual letters, phone chasing |
| Desired workflow (hypothesis) | Queue with priority reasons, cited AI summary, coverage analysis with wording anchors, missing evidence workflow, approval pack assembled automatically |
| Information needs (hypothesis) | Evidence timeline, cover sections, reserve history, fraud signals with reasons, vulnerability flags |
| Risks | Wrong cover decision, AI summary bias, overpayment, poor customer wording, handler burnout |
| Opportunities (hypothesis) | Citation backed assistance, authority aware routing, quality sampling with coaching |
| Success criteria to baseline | Cycle time and quality improving together, reopens and complaints falling |


#### Journey map (hypothesis)

| Stage | Goal | Pain hypothesis | Design response | Measure |
| --- | --- | --- | --- | --- |
| Trigger and entry | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Document hunting may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Understand and prepare | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Document hunting may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Core task | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Document hunting may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Decision or outcome | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Document hunting may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Follow up and trust | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Document hunting may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |


## Underwriters and managers

*Hypotheses for validation, not research findings.*

| Field | Detail |
| --- | --- |
| Goals (hypothesis) | Select risk within appetite, price and condition fairly, explain declines |
| Jobs to be done (hypothesis) | Assess a complete application, apply rules consistently, set conditions, handle referrals fast |
| Pain points (hypothesis) | Incomplete applications, opaque external data, manual document checks, exception creep |
| Current workflow (assumed, to verify) | Email referrals, spreadsheet appetite tracking, manual bureau checks |
| Desired workflow (hypothesis) | Rule trace per application, risk factors with source and freshness, document verification, recommendation with conditions for human decision |
| Information needs (hypothesis) | Risk factors, rule results, document status, prior history within consent, fairness metrics |
| Risks | Unfair decline, prohibited factor use, adverse selection, inconsistent terms |
| Opportunities (hypothesis) | Explainability by design, exception expiry, fairness monitoring |
| Success criteria to baseline | Referral turnaround, decision consistency, decline overturn rate on appeal |


#### Journey map (hypothesis)

| Stage | Goal | Pain hypothesis | Design response | Measure |
| --- | --- | --- | --- | --- |
| Trigger and entry | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Incomplete applications may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Understand and prepare | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Incomplete applications may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Core task | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Incomplete applications may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Decision or outcome | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Incomplete applications may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Follow up and trust | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Incomplete applications may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |


## Fraud and risk analysts

*Hypotheses for validation, not research findings.*

| Field | Detail |
| --- | --- |
| Goals (hypothesis) | Find genuine fraud, protect honest customers, improve signal quality |
| Jobs to be done (hypothesis) | Triage alerts by evidence strength, build a hypothesis, link entities lawfully, record fair outcomes |
| Pain points (hypothesis) | False positives, fragmented entity data, pressure for certainty, outcome feedback missing |
| Current workflow (assumed, to verify) | Spreadsheet link analysis, manual claim history searches, email evidence requests |
| Desired workflow (hypothesis) | Signal reasons with uncertainty, entity graph with sources, investigation workspace, outcome feedback loop |
| Information needs (hypothesis) | Signal breakdown, entity links, claim history, evidence custody, signal precision |
| Risks | Wrongful accusation, discriminatory signals, privacy overreach, evidence mishandling |
| Opportunities (hypothesis) | Probabilistic language guardrails, precision and burden reported together, pattern risk cases |
| Success criteria to baseline | Confirmed outcomes rising while false positive burden and complaints fall |


#### Journey map (hypothesis)

| Stage | Goal | Pain hypothesis | Design response | Measure |
| --- | --- | --- | --- | --- |
| Trigger and entry | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: False positives may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Understand and prepare | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: False positives may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Core task | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: False positives may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Decision or outcome | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: False positives may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Follow up and trust | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: False positives may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |


## AI engineering and ML teams

*Hypotheses for validation, not research findings.*

| Field | Detail |
| --- | --- |
| Goals (hypothesis) | Ship grounded AI that helps staff, prove quality, control cost and incidents |
| Jobs to be done (hypothesis) | Build agents with tools and guardrails, evaluate before release, trace failures, tune RAG and prompts safely |
| Pain points (hypothesis) | Ungrounded output, prompt drift, evaluation data scarcity, cost surprises, provider changes |
| Current workflow (assumed, to verify) | Notebook experiments, manual spot checks, log diving without traces |
| Desired workflow (hypothesis) | Agent registry, tool gateway, golden datasets, evaluation gates, trace explorer, drift and cost dashboards |
| Information needs (hypothesis) | Traces, evaluation results, failure clusters, override reasons, cost per task |
| Risks | Prompt injection, data leakage, silent regression, unsafe tool use |
| Opportunities (hypothesis) | Sandbox to production promotion path, kill switch, red teaming, human override learning |
| Success criteria to baseline | Gate pass rates, groundedness, incident root cause time, cost per completed task |


#### Journey map (hypothesis)

| Stage | Goal | Pain hypothesis | Design response | Measure |
| --- | --- | --- | --- | --- |
| Trigger and entry | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Ungrounded output may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Understand and prepare | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Ungrounded output may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Core task | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Ungrounded output may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Decision or outcome | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Ungrounded output may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Follow up and trust | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Ungrounded output may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |


## Data engineering and analytics teams

*Hypotheses for validation, not research findings.*

| Field | Detail |
| --- | --- |
| Goals (hypothesis) | Provide trusted fresh data for operations, AI and decisions |
| Jobs to be done (hypothesis) | Ingest contracted sources, model curated datasets, prove quality and lineage, answer business questions once |
| Pain points (hypothesis) | Schema drift, silent failures, conflicting metric definitions, access delays |
| Current workflow (assumed, to verify) | Manual extracts, spreadsheet metrics, undocumented pipelines |
| Desired workflow (hypothesis) | Layered Snowflake design, quality rules and incidents, catalog with classification, metric definitions, freshness badges |
| Information needs (hypothesis) | Run status, quality results, lineage, freshness, metric definitions |
| Risks | Sensitive data in wrong layer, misleading metrics, small cohort disclosure, warehouse cost |
| Opportunities (hypothesis) | Contracts, column lineage, masking, cost governance |
| Success criteria to baseline | Freshness SLA attainment, quality incident closure time, metric trust |


#### Journey map (hypothesis)

| Stage | Goal | Pain hypothesis | Design response | Measure |
| --- | --- | --- | --- | --- |
| Trigger and entry | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Schema drift may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Understand and prepare | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Schema drift may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Core task | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Schema drift may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Decision or outcome | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Schema drift may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Follow up and trust | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Schema drift may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |


## Security teams

*Hypotheses for validation, not research findings.*

| Field | Detail |
| --- | --- |
| Goals (hypothesis) | Detect and contain attacks, including AI specific attacks, without blocking honest work |
| Jobs to be done (hypothesis) | Triage events with context, contain accounts and agents, tune detection, prove control effectiveness |
| Pain points (hypothesis) | Alert fatigue, AI events without context, slow containment approval, insider misuse |
| Current workflow (assumed, to verify) | SIEM queues, manual account reviews, email containment requests |
| Desired workflow (hypothesis) | Unified security events including injection, tool abuse and DLP, investigation workspace, containment actions in product |
| Information needs (hypothesis) | Event context, related events, AI traces, access logs, baseline behaviour |
| Risks | Missed insider misuse, stolen credentials, over blocking, ransomware |
| Opportunities (hypothesis) | Purpose based access, anomaly detection, rehearsed incident command |
| Success criteria to baseline | Time to contain, false positive rate, control test pass rate |


#### Journey map (hypothesis)

| Stage | Goal | Pain hypothesis | Design response | Measure |
| --- | --- | --- | --- | --- |
| Trigger and entry | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Alert fatigue may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Understand and prepare | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Alert fatigue may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Core task | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Alert fatigue may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Decision or outcome | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Alert fatigue may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Follow up and trust | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Alert fatigue may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |


## AI governance, compliance and audit

*Hypotheses for validation, not research findings.*

| Field | Detail |
| --- | --- |
| Goals (hypothesis) | Know every AI system, assess risk, approve with conditions, audit decisions |
| Jobs to be done (hypothesis) | Maintain inventory, assess impact and fairness, track controls and evidence, sample outcomes |
| Pain points (hypothesis) | Shadow AI, stale assessments, evidence scattered, approval bottlenecks |
| Current workflow (assumed, to verify) | Spreadsheets and slide decks, email approvals, manual sampling |
| Desired workflow (hypothesis) | Inventory with risk tiers, assessment workflows, control evidence, override and appeal monitoring, immutable audit search |
| Information needs (hypothesis) | Risk tiers, control status, incidents, overrides, decision samples |
| Risks | Rubber stamp approval, unowned AI, unfair outcomes undetected, audit gaps |
| Opportunities (hypothesis) | Conditions with expiry, periodic review, board reporting with limitations stated |
| Success criteria to baseline | Reviews on schedule, conditions closed, sampled actions reconstructable |


#### Journey map (hypothesis)

| Stage | Goal | Pain hypothesis | Design response | Measure |
| --- | --- | --- | --- | --- |
| Trigger and entry | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Shadow AI may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Understand and prepare | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Shadow AI may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Core task | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Shadow AI may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Decision or outcome | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Shadow AI may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Follow up and trust | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: Shadow AI may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |


## Customer service and finance teams

*Hypotheses for validation, not research findings.*

| Field | Detail |
| --- | --- |
| Goals (hypothesis) | Resolve contacts first time and move money accurately under control |
| Jobs to be done (hypothesis) | Verify identity proportionately, see full context, draft accurate replies, pay the right person once |
| Pain points (hypothesis) | System switching, outdated knowledge, manual payment matching, bank detail fraud |
| Current workflow (assumed, to verify) | Multiple legacy screens, knowledge PDFs, spreadsheet reconciliation |
| Desired workflow (hypothesis) | Verified customer view, knowledge with freshness, AI drafting with citations, settlement queue with dual control |
| Information needs (hypothesis) | Policy and claim status, interaction history, payee verification, ledger postings |
| Risks | Identity failure, wrong information, wrong payee, duplicate payment |
| Opportunities (hypothesis) | First contact resolution measurement, knowledge feedback loop, reconciliation automation |
| Success criteria to baseline | Repeat contacts falling, reconciliation breaks falling, zero duplicate settlements |


#### Journey map (hypothesis)

| Stage | Goal | Pain hypothesis | Design response | Measure |
| --- | --- | --- | --- | --- |
| Trigger and entry | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: System switching may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Understand and prepare | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: System switching may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Core task | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: System switching may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Decision or outcome | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: System switching may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |
| Follow up and trust | User goal at this stage follows the group goals and jobs stated in this section, to be validated in research. | Pain hypothesis: System switching may surface here. | Design response: clear next action, owner, timescale wording and help route on every screen in this stage. | Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set. |


## What this document must not be used for

- Do not quote any statement here as user evidence in investor, board or regulatory material.
- Do not set delivery targets from the success criteria until baselines are measured.
- Do not prioritise build order from pain point order in this document. Prioritise from validated research and operational data.
- Replace each hypothesis with findings, method, sample and date as research is completed, and keep the original hypothesis visible for audit of decisions.

