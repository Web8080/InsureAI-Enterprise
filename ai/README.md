# AI

Implementation lives in `backend/app/ai_gateway/` (gateway, providers, context engineering,
AI security), `backend/app/agents/`, `backend/app/rag/` and `backend/app/evaluation/` so the
backend imports one clean package with no duplication. This directory holds the parts that
are not request-path code:

- `fine_tuning/` dataset preparation (dedup, PII scrub, quality filter, instruction
  formatting, train/val/test split) that runs locally, a baseline classifier with real
  metrics (`baseline_results.json`), and a guarded LoRA/QLoRA training script that exits
  clearly without a GPU and ML dependencies. No fine-tuned model is claimed.
- `benchmarks/` harness that measures the local provider (latency, throughput) and writes
  `results.json` by actually running.

Providers: `LocalDeterministicProvider` does real rule-based extractive analysis with
citations, cost 0, labelled. OpenAI, Anthropic, Azure and self-hosted providers are stubs
behind env keys that raise clear not-configured errors and never fake responses.
