# Data Architecture

Snowflake layers, lifecycle, quality, lineage, governance and classification

InsureAI Enterprise planning pack. This document is a plan for a single insurance organisation. It does not claim that any system is built, deployed or in production. Targets are labelled PROPOSED where they are proposals. Example data is synthetic and seed identities use example.test addresses only.


## Classification model

| Classification | Examples | Handling |
| --- | --- | --- |
| PUBLIC | Published product pages, privacy notice, accessibility statement | Publishable after approval, integrity protected |
| INTERNAL | Process guides, queue volumes, non sensitive operational metrics | Staff access by role, no external sharing without approval |
| CONFIDENTIAL | Customer policy and claim records, underwriting data, communications | Purpose based access, masking, encryption, audit, DLP |
| RESTRICTED | Health related claim detail, fraud investigation evidence, credentials references, audit exports | Named role access, dual control for export, enhanced audit, shortest retention consistent with law |


## Snowflake layer design

| Layer | Content | Grain and keys | Access |
| --- | --- | --- | --- |
| RAW | Source extracts as received plus load metadata, batch id, source timestamp | Source grain, natural keys preserved | Data engineering only |
| STAGING | Typed, deduplicated, conformed tables, PII tagged columns | Source entity grain, deduplication keys | Data engineering, quality tooling |
| CLEAN | Validated entities, standardised codes, survivorship applied | Business entity grain, conformed keys | Data engineering, approved data science with masking |
| CURATED | Dimensional and domain datasets for claims, underwriting, customer, fraud, finance and AI | Declared grain per dataset, surrogate keys, slowly changing dimensions where history matters | Analysts and reporting through approved views |
| ANALYTICS | Aggregates, metrics marts, feature datasets, board reporting extracts | Metric grain declared, small cohort suppression applied | Executive and analyst approved views |


### Domain datasets

| Domain | Curated datasets (proposed) | Headline metrics with definitions |
| --- | --- | --- |
| Claims | Claim fact, claim event, evidence, settlement, reserve movement | Volume, cycle time, settlement distribution, reopen rate, complaint rate |
| Underwriting | Application fact, decision, rule evaluation, exception | Funnel conversion, decision mix, referral reasons, decline fairness |
| Customer | Customer dimension masked, contact, retention cohort | Retention, contact reasons, digital adoption, satisfaction |
| Fraud | Alert, signal, investigation outcome | Alert precision, false positive burden, confirmed outcome rate, recovery |
| Finance | Invoice, payment, refund, ledger posting, reconciliation break | Premium income, settlement payable, refund rate, break ageing |
| AI | Agent run, tool call, evaluation result, incident, override | Adoption, groundedness, override rate, cost per task, incident trend |
| Security and audit | Security event, access log, audit aggregate | Event volumes, containment time, access review completion |


## Data lifecycle

1. Capture at source with validation, classification and consent or lawful basis recorded.
2. Ingest under source contract with schema checks, row counts and quarantine for contract breaches.
3. Transform through layers with tests at each stage and lineage recorded to column level.
4. Publish curated and analytics datasets with owner, definition, freshness SLA and access policy.
5. Use for operations, AI features, evaluation and reporting only within stated purpose.
6. Retain by schedule per record type, legal hold overrides deletion, deletion propagates to warehouse, indexes, caches and backups by policy.
7. Archive or destroy with certificate of destruction for restricted data where required.


## Data quality

Quality dimensions are completeness, validity, uniqueness, consistency, timeliness and accuracy against source. Rules have owner, severity, threshold and affected dataset. Critical rule failure marks the dataset stale, alerts owners and consumers, and blocks board reporting use until cleared or explicitly caveated. Quality incidents follow detection, triage, root cause, backfill with approval for sensitive data, prevention action and closure. Quality scores are shown in the catalog and on analytics screens as freshness and quality badges.


## Lineage, catalog and governance

- Column level lineage from source field through transformations to dataset, report and AI feature, with impact analysis before schema change.
- Catalog entry per dataset: owner, steward, classification, permitted uses, retention, quality score, freshness, access request route.
- Metric definitions owned once: name, formula, grain, filters, limitations, owner and change history. Reports cite definition version.
- Access by purpose and classification with masking policies in Snowflake, row access policies where needed, and query audit.
- Warehouse cost governance: resource monitors, auto suspend, query cost caps, workload tagging by team and dataset.
- AI feature governance: feature definition, lineage, freshness, training and serving consistency, bias and drift monitoring.


## Privacy in data and AI

- Minimise personal data in analytics and AI context. Prefer aggregates, masked identifiers and purpose limited extracts.
- Small cohort suppression and aggregation thresholds for customer analytics, proposed threshold to be set with data protection advice.
- Subject rights workflows search operational stores, document store, vector index, warehouse layers and evaluation datasets.
- Training and fine tuning datasets require consent or other lawful basis record, redaction, memorisation testing and deletion handling.
- Synthetic data for development, testing and demos is labelled synthetic and generated without copying production records.


## Dataset contracts and ownership

Every dataset has a contract: owner, steward, source systems, grain, primary keys, classification, retention, freshness SLA, quality rules, permitted uses and consumers. Contract breaches quarantine data and alert owners. Schema changes follow additive first, versioned breaking change with consumer approval and lineage impact analysis.

| Domain | Contract focus | Quality rules examples |
| --- | --- | --- |
| Claims | Claim grain, event history, settlement and reserve movements reconcile to finance | No negative settlement without reversal record, closure requires outcome code, evidence hash present |
| Underwriting | Application grain, decision and rule version traceability | Decline requires approved reason, decision timestamp after submission, rule version present |
| Customer | Masked identifiers, consent and preference history | Contact details validated, vulnerability flag requires consent record |
| Fraud | Alert to outcome linkage, probabilistic score bands | Outcome requires analyst and approval where adverse, dismissal reason present |
| Finance | Ledger balance, payment allocation, reconciliation status | Debits equal credits per posting, duplicate provider event rejected |
| AI | Run, tool call, evaluation and override completeness | Every run has agent version, prompt version, model version and outcome |


### Retention schedule approach

Retention periods are set per record type with legal, compliance and data protection input, covering policy, claim, underwriting, fraud, communications, audit, AI traces, evaluation datasets and warehouse layers. Legal hold suspends deletion for in scope records. Deletion jobs report counts and failures, propagate to indexes and caches, and are themselves audited. Backup expiry aligns with retention so deleted data does not silently persist beyond policy, subject to legal advice.

