# AI Governance

APIs: `/api/v1/governance/ai-systems`, `/risk-assessments`, `/incidents`, `/approvals`.
Seeded AI systems inventory, prompt registry with versions (`/api/v1/ai/prompts`), model
registry (`/api/v1/ai/models`), human-in-the-loop approval queue with
approve/reject/modify/request-info/escalate and recorded feedback, evaluation runs with a
regression gate (`/api/v1/ai/evaluations/run`). AI recommends, a human decides.
