# Threat model

Scope: the InsureAI Enterprise platform as deployed from this repo
(frontend, backend API, Postgres, Redis, object storage, AI layer,
warehouse). Method: STRIDE per boundary, with insurance-specific abuse
cases. This is a design threat model, not a penetration test report; no
testing results are claimed.

## Assets

Customer identity and contact data, policies, claims and their documents
(including medical and identity evidence), payment metadata, underwriting
and fraud decisions, AI run records, audit trail, credentials and secrets,
warehouse analytics.

## Trust boundaries

1. Browser to frontend and API (untrusted network, JWT authenticated).
2. API to database, Redis and object storage (private network).
3. API to AI provider (local by default; external if a hosted provider is
   enabled).
4. Operational data to warehouse (batch export and load).
5. Staff roles to consequential actions (human decision boundary).

## Threats and mitigations

| Threat | Example | Mitigation in design |
|---|---|---|
| Spoofing | Credential stuffing against customer portal | Strong password policy at the identity layer, short-lived JWTs, rate limiting and MFA as deployment additions, audit of logins |
| Tampering | Altered claim amount or document after submission | SHA-256 document hashes, audit events on changes, versioned object storage, database constraints |
| Repudiation | Staff denies approving a claim | Human decision recorded with actor and timestamp, append-style audit trail, AI run joined to the decision |
| Information disclosure | Customer reads another customer's claim by guessing IDs | Object-level authorisation on every record, unguessable internal IDs at the API boundary, tests for cross-customer access |
| Information disclosure | Analyst exports raw PII from warehouse | Analysts limited to CURATED/ANALYTICS, masking policies on email, phone, address, date of birth |
| Denial of service | Upload flood, expensive AI or report requests | Upload size and type limits, queue-backed background work, autoscaling, ALB and ingress timeouts |
| Elevation of privilege | Support role performs underwriting decision | RBAC checks per endpoint, role changes audited, least-privilege IAM and warehouse roles |
| Fraud abuse | Fabricated claim with generated documents | Fraud rules and alerts, document provenance and hash, handler review, AI signals never auto-decide |
| Prompt injection | Claim document text instructs the AI to approve | Retrieved and uploaded content treated as data, not instructions; tool allow-lists; human decision required; output checks |
| Data exfiltration via AI | Prompt asks for other customers' data | Minimum-data prompts, retrieval scoped to the case, PII rules, run logging and review |
| Supply chain | Compromised dependency or container image | CI audits, CodeQL, secret scanning, pinned actions, image rebuilds through CI |
| Secret leakage | Key committed to repo or baked into image | Secrets manager injection, gitleaks in CI, placeholder-only templates, generated secrets never output |
| Insider misuse | Staff browses celebrity or neighbour records | Role scoping, audited document access, auditor role with read-only governance access |
| Ransomware / destructive attack | Encrypted database and documents | Versioned S3, RDS backups, private networking, restore procedures in DISASTER_RECOVERY.md |

## Residual risks, stated plainly

- MFA, SSO, WAF and rate limiting are deployment-layer controls a real
  insurer must enable; they are not configured by this repo alone.
- A hosted AI provider introduces a new data processor and prompt-data
  risk that needs contractual and technical review before enablement.
- Fraud detection quality depends on real labelled outcomes this platform
  does not have yet. Scores are signals for humans, with no accuracy claim.
- Social engineering of staff and customers sits outside the software
  boundary and needs organisational controls and training.
