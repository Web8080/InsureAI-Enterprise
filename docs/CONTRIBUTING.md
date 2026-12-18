# Contributing

## Ground rules

- **Synthetic data only.** Development, tests, demos and screenshots use
  generated `example.test` data. Real customer data never enters the
  repo, a fixture, an issue or a pull request.
- **No em dash character** anywhere: code comments, docs, commit messages,
  UI copy. Use commas, full stops or hyphens.
- **Never fake a connection or a metric.** Integrations without real
  credentials (Snowflake, email, SMS, malware scanning, hosted AI) stay
  honest local implementations that record and queue. Numbers in docs are
  labelled synthetic-run results or proposed targets.
- **AI recommends, humans decide.** No change may let an agent take a
  consequential action (claim decision, underwriting decision, payment)
  without a recorded human decision.
- **No secrets in the repo.** Placeholders in `.env.example` and templates
  only. CI secret scanning is blocking.

## Workflow

1. Branch from `main`: `feat/<short-name>`, `fix/<short-name>`,
   `docs/<short-name>`.
2. Keep changes scoped. One concern per pull request; call out contract
   changes (API, schema, environment variables) explicitly.
3. Run what CI runs before pushing:

   ```bash
   scripts/test.sh
   cd data-engineering && python -m unittest discover -s tests
   ```

4. Open the pull request with: what changed, why, how it was verified
   (commands and real output), and any boundary or limitation introduced.
5. Review focuses on authorisation boundaries, decision rules, data
   handling and honesty of claims, not just style.

## Pull request checks

CI (`.github/workflows/ci.yml`) runs: backend ruff lint and pytest on
SQLite, frontend typecheck when defined and production build, data
pipeline unit tests plus a generate-and-run smoke test with quality gate,
AI evaluation, gitleaks secret scan (blocking), pip-audit and npm audit
(non-blocking, findings triaged in the PR), CodeQL, and container builds
for both images with compose validation. A red blocking check means the
PR is not ready; a non-blocking audit finding needs a triage note.

## Code conventions

- Backend: FastAPI, typed models, explicit RBAC per endpoint, one error
  shape (see API.md), migrations for every schema change.
- Frontend: Next.js, API access through one client, no business rules
  duplicated from the backend.
- Data engineering: pure cleaning functions with unit tests, quality
  checks for every new table, lineage and DLQ behaviour preserved.
- Docs: update the relevant file in `docs/` in the same PR as the
  behaviour change. Architecture, security and governance docs are part
  of the product, not an afterthought.
- Terraform and k8s: least privilege by default, no hardcoded credentials,
  placeholders clearly marked `REPLACE_WITH_...`.

## Definition of done

Behaviour implemented and tested, CI green, docs updated, synthetic-data
and honesty rules respected, and anything that could not be verified
(for example Docker or terraform runs on a machine without the binaries)
stated plainly in the PR instead of implied.
