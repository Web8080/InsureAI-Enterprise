# Agents

Implementation: `backend/app/agents/__init__.py`. Supervisor routes to claims, policy,
underwriting, fraud/risk, customer service, document, research and reporting agents. Each
agent has a tool allowlist. Every tool defines name, description, required role, required
permission, input/output schema, risk level, audit and approval flags, enforced in code.
High-risk tools (`approve_claim_payment`, `bind_policy`, `send_customer_message` above the
GBP 1000 threshold) create human approval items instead of executing.
