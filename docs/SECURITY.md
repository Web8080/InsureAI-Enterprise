# Security

Security posture for a single-insurer platform handling claims, payments
metadata, identity documents and AI-assisted decisions. Controls below are
the design intent implemented across backend, infra and warehouse code;
where a control depends on an external service, that boundary is stated.

## Principles

- Least privilege everywhere: RBAC in the app, IAM roles scoped to named
  buckets, warehouse roles that cannot read raw PII, network policies and
  security groups that only allow the next hop.
- AI recommends, humans decide. No automated final decision on a claim,
  underwriting outcome or payment.
- Secrets never in the repo. Environment or secrets manager only.
  `.env.example` carries placeholders; CI runs a gitleaks secret scan.
- Synthetic data only in development and demos, labelled `is_synthetic`,
  `example.test` emails. Real customer data never enters this repo.
- Audit everything consequential: staff actions, AI runs, human decisions,
  document access, role changes.

## Controls

| Area | Control |
|---|---|
| Authentication | JWT bearer tokens, `JWT_SECRET` from secrets manager, short access-token lifetime (`ACCESS_TOKEN_EXPIRE_MINUTES`), seed users only when `SEED_DEMO_DATA=true` and never in prod |
| Authorisation | Role-based access (claims handler, underwriter, admin, auditor, support, customer); customers see only their own policies, claims and documents |
| Transport | TLS at the ALB or ingress (TLS 1.2+ policy), HTTP redirects to HTTPS, Redis transit encryption in AWS |
| Data at rest | RDS storage encryption, S3 server-side encryption, ElastiCache at-rest encryption, encrypted volumes |
| Secrets | AWS Secrets Manager injected into ECS tasks; Kubernetes secrets created from a secrets manager, template in repo is placeholder-only; generated DB and JWT secrets in terraform, never output |
| Network | Private subnets for tasks, RDS and Redis; security-group chain ALB to ECS to data; k8s default-deny NetworkPolicy with explicit allows |
| Documents | Upload metadata with SHA-256; malware-scan boundary: without a scanner endpoint uploads remain pending or quarantined, never marked clean; downloads authorised and audited |
| AI safety | Agent registry with owner and risk tier, allow-listed tools, human review queue, run logging, evaluation gates before prompt or model changes |
| Warehouse PII | Analysts read CURATED and ANALYTICS only; email, phone, address and date of birth masked by Snowflake masking policies except for ETL and admin roles |
| Supply chain | CI dependency audits (pip-audit, npm audit, non-blocking but triaged), CodeQL, container builds in CI, pinned action versions |
| Audit | `audit_events` for staff actions with actor, role, entity and IP; AI runs with human decision; pipeline runs, DLQ and lineage in the warehouse |
| Backups | RDS automated backups 7 days, S3 versioning on documents and data lake, see DISASTER_RECOVERY.md |

## Data classification

| Class | Examples | Handling |
|---|---|---|
| Restricted | Identity documents, medical reports, payment details | Encrypted storage, authorised and audited access, masked in warehouse, never in logs or prompts in raw form |
| Confidential | Claims, underwriting decisions, fraud alerts, customer contact details | RBAC, audit, masking for analysts |
| Internal | Aggregates, AI usage metrics, pipeline reports | Staff access, no customer-level PII needed |
| Public | Marketing pages, product descriptions | No controls beyond publishing review |

## Known boundaries and gaps

- Email, SMS and malware scanning are integration boundaries. Without
  provider credentials the platform records intent locally; it does not
  claim messages were sent or files were scanned.
- The local AI provider needs no key and sends nothing externally. A
  hosted provider changes the data-flow picture and needs a DPIA-style
  review, data-processing terms and prompt PII rules before enablement.
- Rate limiting, WAF, SSO/SAML and MFA are deployment-layer additions for
  a real insurer rollout; the design leaves room (ALB, JWT claims) but
  this repo does not claim they are configured.
- Penetration testing and formal compliance certification (for example
  ISO 27001, SOC 2) are organisational programmes, not properties of this
  codebase, and are not claimed here.

See THREAT_MODEL.md for threats and mitigations, AI_GOVERNANCE.md for AI
controls, and DISASTER_RECOVERY.md for backup and restore.
