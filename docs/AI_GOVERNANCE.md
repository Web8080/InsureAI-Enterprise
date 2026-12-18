# AI governance

The rule that governs everything else: **AI recommends, humans decide** on
consequential actions. A claim approval or decline, an underwriting
decision, a payment and any customer communication with legal or financial
effect require an accountable human decision, recorded with the AI output
that informed it.

## Agent registry

Every AI agent is registered before it runs: name, purpose, owner, risk
tier (low, medium, high) and status (active, paused, retired). Unregistered
agents do not run. The registry is data, not documentation: it lives in the
`agents` table, flows through the warehouse, and pauses or retirements take
effect through status, not code deploys.

## Risk tiers and human review

| Tier | Examples | Control |
|---|---|---|
| Low | Document summarisation, internal search | Logged runs, sampled human review |
| Medium | Claim triage suggestions, customer reply drafts | Human approves, edits or rejects before use |
| High | Fraud signal review, underwriting assistance | Named human decision required, second pair of eyes for declines, full audit |

Human decisions are recorded as approved, edited, rejected or pending on
every AI run. A rising edit or reject rate is a quality signal, not an
inconvenience, and feeds EVALUATION.md.

## Provider boundary

The default provider is local and deterministic: no API key, no external
call, cost genuinely 0, output reproducible for evaluation. Hosted model
providers are an integration boundary behind the same interface. Enabling
one requires, before any customer data flows: data-processing terms,
retention and training-use terms, region pinning, PII rules for prompts,
per-run cost metering and an evaluation pass against the local baseline.
Nothing in this repo fakes a hosted connection.

## Data rules for AI

- Prompts carry the minimum data for the task. Restricted documents
  (identity, medical) are summarised or referenced, not pasted wholesale.
- Retrieved passages are shown with citations so reviewers can check the
  grounding of an output instead of trusting it.
- Synthetic data is labelled and never mixed into evaluation sets as if
  it were real customer data.
- AI outputs are stored with the run record: task, provider, model,
  tokens, latency, cost, status and human decision. Analytics over
  `fact_ai_runs` report usage, cost and approval rates from that record.

## Change control

Prompt, model, retrieval or tool changes go through the evaluation harness
(EVALUATION.md) and the normal pull-request process (CONTRIBUTING.md). A
change that regresses a gated metric does not ship until the regression is
understood and accepted by the agent owner. High-tier agents additionally
need owner sign-off recorded on the change.

## Incident handling

If an agent produces harmful, wrong or leaking output: pause it in the
registry first, preserve run records, identify affected decisions through
the audit trail, notify the accountable owner, and only re-enable after a
fix passes evaluation. Pausing is a status change, available immediately,
not a deployment.

## Accountability

Each agent has a named owner. Each consequential decision has a named human
decider. The audit trail joins the two. Governance reporting (run volumes,
approval rates, cost, latency, incidents) comes from warehouse analytics,
not hand-written figures.
