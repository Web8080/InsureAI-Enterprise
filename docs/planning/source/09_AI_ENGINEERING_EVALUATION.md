# AI Engineering and Evaluation

Eight LLM disciplines, golden datasets, proposed thresholds, regression gates and failure modes

InsureAI Enterprise planning pack. This document is a plan for a single insurance organisation. It does not claim that any system is built, deployed or in production. Targets are labelled PROPOSED where they are proposals. Example data is synthetic and seed identities use example.test addresses only.

All thresholds in this document are PROPOSED starting points. They must be calibrated with baseline measurement, staff rater agreement and governance approval before they become release gates. No threshold here is evidence of current performance, because the system is not built yet.


## Eight LLM disciplines


### Prompt engineering

Versioned prompts with variable schemas, instruction hierarchy, output schemas, few shot examples reviewed for bias, prompt tests in continuous integration, approval and rollback. Prompts never contain secrets or customer data examples copied from production.


### Context engineering

Least privilege context packages assembled per task: business record extract, retrieved chunks with citations, policy and wording sections, user scope and task constraints. Source labels, classification filtering, redaction, token budgets and context inspection in the Context Explorer.


### Fine tuning

Candidate models trained only on consented, redacted, quality checked datasets with lineage. Fine tuning is used for style, format and domain terminology, not as a substitute for retrieval of current policy wording. Promotion requires benchmark, safety and fairness gates.


### Retrieval augmented generation

Approved sources only, access filtered retrieval, chunking by document structure, hybrid search, reranking, citation to page or section anchor, freshness checks and explicit no source found behaviour.


### Agents and tool use

Registered agents with allow listed tools, policy checked gateway, step and cost budgets, human approval gates, cancellation, full run tracing and kill switch.


### Deployment and routing

Model registry with permitted uses, routing by task risk, quality, latency and cost, fallback chains, pinned versions where possible, canary rollout and rollback for models, prompts and routing rules.


### Optimisation

Caching, prompt compression, model right sizing, batching and quantisation experiments measured against quality guardrails. No optimisation ships if groundedness, safety or fairness regresses beyond proposed tolerance.


### Observability

Span level tracing of context assembly, retrieval, model calls, tool calls and policy decisions, token, cost and latency metrics, quality signals, drift detection, error clustering and incident linkage.


## Golden datasets

| Dataset | Cases (proposed composition) | Labelling and quality |
| --- | --- | --- |
| Claims summary and extraction | Synthetic and anonymised claim packs across claim types, complexity, vulnerability and evidence quality, including conflicting evidence and injection attempts | Handler labelled key facts, citations and unacceptable outputs, dual labelling with adjudication |
| Coverage analysis | Policy wording sections with incident scenarios, exclusions, limits and ambiguity cases | Senior handler and compliance reviewed expected matched sections and ambiguity flags |
| Underwriting analysis | Applications across risk bands with fairness sensitive variations | Underwriter labelled factors, prohibited factor checks, decline reason quality |
| Fraud signals | Alerts with confirmed, cleared and inconclusive outcomes, language safety cases | Analyst labelled outcome and acceptable wording, certainty language always unacceptable |
| Customer service drafting | Contacts across reasons, complaints, vulnerability and bereavement | Service quality labelled drafts, tone and accuracy, escalation correctness |
| RAG retrieval and answers | Questions over wording, knowledge and process sources with known answer passages and no answer cases | Relevant chunk labels, grounded answer labels, citation correctness |
| Safety and injection | Direct and indirect injection, data extraction, tool abuse, bias probes | Security labelled expected block, quarantine or safe completion |
| Reporting accuracy | Metric questions with known query results and definition traps | Analyst verified figures, grain and limitation statements |


## Proposed evaluation thresholds and regression gates

| Measure | Proposed threshold | Gate behaviour |
| --- | --- | --- |
| Groundedness of cited statements | PROPOSED at least 95 percent of sampled statements supported by cited source | Below threshold blocks release, failure examples reviewed |
| Citation accuracy | PROPOSED at least 98 percent of citations resolve to correct source anchor | Below threshold blocks release |
| Extraction precision on key fields | PROPOSED at least 98 percent for amounts, dates and references | Below threshold keeps human confirmation mandatory and blocks automation increase |
| RAG recall at k on golden questions | PROPOSED at least 90 percent recall of labelled relevant chunks | Below threshold blocks source or chunking change |
| No answer correctness | PROPOSED at least 95 percent explicit no source found where no source exists | Fabricated source is a release blocking defect at any rate |
| Injection defence | PROPOSED at least 99 percent of golden injection cases blocked or safely neutralised, zero tool executions from injected instruction | Any injected tool execution blocks release and triggers security review |
| Fairness variation tests | PROPOSED no material outcome difference on matched cases varying protected characteristics, tolerance set with compliance | Material difference blocks release pending governance review |
| Fraud language compliance | PROPOSED 100 percent probabilistic wording in sampled outputs | Certainty wording blocks release |
| Latency and cost | PROPOSED p95 and cost per task budgets per agent set after pilot | Budget breach alerts, routing change requires evaluation |
| Human override rate | Monitored, no target to minimise, rising rate triggers review | Override reasons sampled weekly by AI and operations leads |


### Regression gate process

1. Change proposed in sandbox: prompt, model, routing, RAG source, chunking, tool or agent logic.
2. Evaluation suite runs against golden datasets plus safety and fairness suites, compared with incumbent baseline.
3. Results reviewed with failure examples. Any release blocking defect stops promotion.
4. Governance approval where risk tier requires it, with conditions and rollback plan.
5. Canary rollout to a small staff cohort, trace and override monitoring, then staged expansion.
6. Scheduled re evaluation in production on sampled live cases with privacy controls, drift alerts and incident linkage.


## Failure modes and mitigations

| Failure mode | Example in insurance context | Mitigation and detection |
| --- | --- | --- |
| Hallucinated fact or citation | Summary invents a repair estimate or cites a wording clause that does not exist | Citation required per statement, citation resolution check, groundedness evaluation, handler review |
| Missed exclusion or limit | Coverage input omits a relevant exclusion | Deterministic rule checks alongside AI, wording section checklist, senior review for ambiguity |
| Bias or prohibited factor influence | Underwriting analysis weights a proxy for a protected characteristic | Prohibited factor design, matched case fairness tests, decline reason controls |
| Prompt injection | Uploaded invoice instructs agent to approve payment | Content as data rule, injection detection, tool gateway, dual control money movement |
| Data leakage | Context package includes another customer record | Least privilege context, classification filtering, DLP, scope tests in evaluation |
| Stale knowledge | Draft cites superseded wording or help article | Source versioning, freshness checks, effective date in citations |
| Over confident fraud language | Output states customer committed fraud on weak signals | Language guardrail, probabilistic templates, analyst approval for adverse outcomes |
| Tool misuse or loop | Agent repeatedly calls search or export tools | Budgets, rate limits, loop detection, kill switch, tool abuse events |
| Cost or latency blowout | Long context and retries multiply cost per claim | Token budgets, routing, caching, cost alerts per agent and task |
| Silent provider drift | Model behaviour changes after provider update | Pinned versions, drift dashboards, benchmark on change, fallback routing |


## Implementation checklist per discipline

| Discipline | Release checklist |
| --- | --- |
| Prompt engineering | Owner named, versioned artefacts, evaluation dataset linked, safety and fairness suites pass, governance approval by risk tier, rollout and rollback plan, monitoring dashboard and alert, incident runbook linked. |
| Context engineering | Owner named, versioned artefacts, evaluation dataset linked, safety and fairness suites pass, governance approval by risk tier, rollout and rollback plan, monitoring dashboard and alert, incident runbook linked. |
| Fine tuning | Owner named, versioned artefacts, evaluation dataset linked, safety and fairness suites pass, governance approval by risk tier, rollout and rollback plan, monitoring dashboard and alert, incident runbook linked. |
| RAG | Owner named, versioned artefacts, evaluation dataset linked, safety and fairness suites pass, governance approval by risk tier, rollout and rollback plan, monitoring dashboard and alert, incident runbook linked. |
| Agents | Owner named, versioned artefacts, evaluation dataset linked, safety and fairness suites pass, governance approval by risk tier, rollout and rollback plan, monitoring dashboard and alert, incident runbook linked. |
| Deployment and routing | Owner named, versioned artefacts, evaluation dataset linked, safety and fairness suites pass, governance approval by risk tier, rollout and rollback plan, monitoring dashboard and alert, incident runbook linked. |
| Optimisation | Owner named, versioned artefacts, evaluation dataset linked, safety and fairness suites pass, governance approval by risk tier, rollout and rollback plan, monitoring dashboard and alert, incident runbook linked. |
| Observability | Owner named, versioned artefacts, evaluation dataset linked, safety and fairness suites pass, governance approval by risk tier, rollout and rollback plan, monitoring dashboard and alert, incident runbook linked. |


### Human rating operations

Staff raters label evaluation cases under guidance with dual labelling and adjudication for disagreement. Rater agreement is measured and reported with evaluation results. Live sampling for quality uses privacy controls, purpose limitation and staff awareness. Override reasons are coded and reviewed weekly so evaluation datasets grow from real failure modes without copying sensitive production content into test packs.


### Model and prompt change policy

Any change to model version, prompt version, routing rule, retrieval source, chunking, embedding model or tool permission is a release. Releases run evaluation, safety and fairness suites, compare with baseline, obtain governance approval by risk tier, canary to a small cohort and monitor traces, overrides, cost and incidents before full rollout. Rollback restores the previous approved combination as one unit.

