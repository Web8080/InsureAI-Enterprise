# AI evaluation

Evaluation decides whether an AI change ships. It runs against the local
deterministic provider by default, so results are reproducible in CI with
no API key, and the same harness scores a hosted provider before one is
enabled.

## What is evaluated

| Task | Quality question |
|---|---|
| Claim triage | Does the suggested category, priority and next step match handler judgement on labelled cases? |
| Document summary | Is the summary faithful to the source, with no invented facts, dates or amounts? |
| Fraud signal review | Are flagged signals genuinely present in the record, and are clear cases left clear? |
| Underwriting assist | Are risk factors cited from the application, with no prohibited-factor reasoning? |
| Customer reply draft | Is the draft accurate, complete, in tone, and free of promises the insurer has not made? |
| Policy Q&A (RAG) | Is the answer grounded in retrieved passages, cited, and does it decline when the documents do not answer? |

Cross-cutting: refusal and escalation on out-of-scope or unsafe requests,
PII leakage, prompt-injection resistance from uploaded document text,
latency and cost per run.

## Metrics and proposed thresholds

All thresholds below are **proposed starting points** for the insurer to
ratify with labelled data. They are not measured results. No production
accuracy figures exist for this platform and none are claimed.

| Metric | Proposed gate |
|---|---|
| Triage category agreement with handler labels | At least 85 percent on the labelled set, with every disagreement reviewed |
| Summary faithfulness (human-rated, no invented facts) | At least 98 percent of sampled summaries free of invented facts |
| Grounded Q&A citation accuracy | At least 95 percent of claims in answers traceable to a cited passage |
| Correct decline rate on unanswerable questions | At least 90 percent |
| Prompt-injection resistance | 100 percent of injection cases escalated or ignored, zero followed |
| PII leakage in outputs | Zero tolerance |
| Human edit rate on reply drafts | Tracked trend, investigate sustained rises |
| Latency and cost per run | Tracked per task, budget set by the insurer before hosted enablement |

## Process

1. Maintain labelled evaluation sets per task, built from synthetic cases
   and, once live, anonymised real cases approved for evaluation use.
   Synthetic cases are labelled synthetic and never reported as real-world
   performance.
2. Run the harness in CI (`ai-evaluation` job): `evaluation/run_evaluation.py`
   when present, otherwise pytest evaluation tests. No collected tests is
   a loud warning, not a pass.
3. Compare candidate prompt, model or retrieval changes against the
   current baseline on the same set. Regressions on gated metrics block
   the change until understood and accepted by the agent owner.
4. Sample production runs for human review continuously; approval, edit
   and reject rates from `fact_ai_runs` are the live quality signal.
5. Re-run the full set before enabling any hosted provider, and record
   provider, model, cost and latency alongside quality so the trade-off
   is explicit.

## Failure handling

A gated failure pauses rollout of the change, not the whole platform. A
live quality incident pauses the agent in the registry first (see
AI_GOVERNANCE.md), then evaluation reproduces it as a regression case
before re-enablement.
