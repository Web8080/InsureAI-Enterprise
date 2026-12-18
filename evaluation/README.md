# Evaluation

`golden_dataset.json` holds synthetic golden cases. `POST /api/v1/ai/evaluations/run`
actually runs the local deterministic provider against them and stores real metrics:
classification accuracy, structured output validity, citation accuracy, escalation
accuracy, latency, plus a regression gate (accuracy at least 0.5, validity at least 0.9,
citation accuracy at least 0.5). Implementation: `backend/app/evaluation/__init__.py`.
