# Testing

## Strategy

Test the behaviour that protects customers and money first: authorisation
boundaries, claim and underwriting decision rules, human-review gates,
data cleaning and quality, and the contracts between frontend, backend and
pipeline. Prefer fast deterministic tests with synthetic data; the local
AI provider exists partly so AI workflow tests are reproducible with no
API key and no network.

| Layer | What | Where | Runner |
|---|---|---|---|
| Unit | Cleaning, quality checks, business rules, provider logic | `data-engineering/tests/`, `tests/` | unittest / pytest |
| API integration | Auth, RBAC, object-level access, claim lifecycle, idempotency, error shape | `tests/` against SQLite | pytest |
| Frontend | Typecheck, production build, component behaviour where present | `frontend/` | npm scripts, CI build |
| Pipeline smoke | Generate synthetic data with defects, run ETL, quality gate, lineage | CI `data-pipeline` job | pipeline CLI |
| AI evaluation | Task quality, grounding, refusal and escalation behaviour | `evaluation/` | see EVALUATION.md |
| Container | Backend and frontend images build, compose file validates | CI `containers` job | docker build |
| Security | Secret scan blocking, dependency audits triaged, CodeQL | CI `security` and `codeql` jobs | gitleaks, pip-audit, npm audit |

## Rules

- Synthetic data only. Tests generate or seed `example.test` records;
  real customer data never enters a test, fixture or snapshot.
- A missing suite is reported as missing, never counted as passed.
  `scripts/test.sh` follows this and so does CI.
- Audit jobs (pip-audit, npm audit) are non-blocking in CI and labelled
  as such; findings must be triaged, not ignored. Test failures, lint,
  typecheck, build and the secret scan are blocking.
- The AI evaluation job tolerates exactly one thing: no evaluation tests
  collected yet (pytest exit code 5), reported as a loud warning. Real
  failures fail the build.
- Flaky tests get fixed or quarantined with an owner and a date, never
  retried into green.

## Running locally

```bash
scripts/test.sh                                   # everything present
cd data-engineering && python -m unittest discover -s tests -v
python -m pytest tests -q                         # backend, SQLite
cd frontend && npm run build                      # plus typecheck if defined
```

## What is not covered yet, honestly

Load and performance testing, browser end-to-end journeys, accessibility
audits and penetration testing are required before a real insurer launch
and are not claimed by this repo. The seams exist (health endpoints,
synthetic data at scale, deterministic AI) so those suites can be added
without redesign.
