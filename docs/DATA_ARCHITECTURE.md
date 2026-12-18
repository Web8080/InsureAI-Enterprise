# Data architecture

## Sources and lifecycle

Operational data is created by the backend in PostgreSQL (SQLite for bare
local runs). Documents live in object storage with metadata in the
database. AI runs, audit events and communications are first-class records,
not log afterthoughts. The lifecycle for analytics is:

```text
operational DB / CSV export
  -> RAW       verbatim landing with provenance (_loaded_at, _source_file, _batch_id)
  -> STAGING   trimmed, typed, deduplicated on primary key, latest updated_at wins
  -> CLEAN     validated and normalised; rejects to dead letter queue with
               reasons, referential cascade so clean data is consistent
  -> CURATED   dim_customer, dim_policy, fact_claims, fact_payments, fact_ai_runs
  -> ANALYTICS claims, underwriting, fraud, AI usage, aggregates, payments
```

Locally this runs as `data-engineering/` (pure Python stdlib, SQLite
warehouse with layer prefixes). In Snowflake the same layers are schemas
with DDL, COPY INTO loads, MERGE upserts, masking policies and
least-privilege roles in `snowflake/`. The cleaning rules and quality
checks are deliberately the same in both, so local results predict
warehouse behaviour.

## Entities

Customers, policies, claims, payments, documents, communications, agents,
AI interactions, fraud alerts, underwriting decisions, staff activity,
audit events and claim events. Full columns in `data/DATA_DICTIONARY.md`.
Business keys are human-readable and validated: `CUST-000001`,
`INS-MOT-100001` policy numbers, `CLM-2026-100001` claim numbers.

## Cleaning rules

ID, policy-number and claim-number normalisation; ISO date parsing with
invalid dates rejected; email, postcode and address validation; category
vocabularies with a small alias map and unknown categories rejected rather
than coerced; non-negative money; 0 to 1 scores; deduplication keeping the
latest `updated_at`; missing required fields rejected. Nothing is silently
fixed into a plausible-looking value: repair only where the repair is
unambiguous (case, whitespace), reject with a reason everywhere else.

## Quality gates

Schema, null required fields, duplicate primary keys, business-key
uniqueness, referential integrity across nine relationships, value ranges,
freshness and cross-field consistency, reported as pass, warn or fail per
check in JSON and markdown, and stored in `quality_results`. A fail means
the curated layer for that table is not to be trusted until the source is
fixed. Pipeline runs, dead-letter records and lineage are stored alongside,
so any number in a report can be traced to the run and rows behind it.

## Analytical models

Claims volume by month and status, claim processing time by type,
underwriting turnaround by decision, fraud alerts by severity and status,
AI usage with runs, latency, tokens, cost and human approvals, customer
and policy aggregates, payments summary. These are descriptive models over
recorded facts. Fraud scores and risk scores are signals for human review,
never automated decisions.

## Privacy and retention

Analysts read CURATED and ANALYTICS only. Email, phone, address and date
of birth are masked in Snowflake for every role except ETL and admin.
Synthetic development data carries `is_synthetic = true` through every
layer. Retention periods for real customer data are a policy decision for
the insurer (regulatory record-keeping, erasure rights, legal hold) and
are enforced with lifecycle rules and deletion workflows at deployment;
this repo provides the hooks (S3 lifecycle, versioning, audit) and does
not invent a retention schedule.

## Scaling path

The generator scales to 10,000 customers, 15,000 policies, 8,000 claims,
50,000 documents, 100,000 claim events and 100,000 audit events by CLI
argument. The local pipeline is batch and single-node by design for
development. Production scaling moves the same layers to Snowflake loads
from the data-lake bucket, scheduled after operational exports, with
warehouse sizing per workload. Streaming ingestion is a future option, not
a current claim.
