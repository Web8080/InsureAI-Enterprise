# Permission Matrix

Role by resource by action by data scope by approval by audit, for all roles

InsureAI Enterprise planning pack. This document is a plan for a single insurance organisation. It does not claim that any system is built, deployed or in production. Targets are labelled PROPOSED where they are proposals. Example data is synthetic and seed identities use example.test addresses only.

Authorisation combines RBAC with ABAC attributes: department, team, assignment, record sensitivity, data classification, purpose, authority limit and time bound grants. The matrix states the maximum scope per role. Actual access is narrower where assignment or purpose does not apply. Denied access is audited and does not leak record existence. Privileged and toxic combinations require dual control and security approval. Access reviews run on a risk based schedule, proposed quarterly for privileged roles and six monthly for standard staff roles, to be confirmed by security.

| Role | Resource | Actions | Data scope | Approval required | Audit |
| --- | --- | --- | --- | --- | --- |
| Customer | Own policy, claim, payment, message | Read, create FNOL, upload, pay, message | Own records only | Step up for sensitive changes | All writes and downloads |
| Claims Handler | Claim, evidence, communication | Read, update, propose settlement, draft message | Assigned and queue scope | Manager approval above authority | All decisions and customer sends |
| Claims Manager | Claim queue and approvals | Assign, approve, quality review | Team scope | Second approver for own proposals | Approvals and reassignments |
| Underwriter | Application, risk data, documents | Read, request information, decide within authority | Assigned applications | Senior review for referral and high value | Decisions and data access |
| Underwriting Manager | Applications and exceptions | Approve exceptions, escalate, quality review | Team scope | Head approval for appetite exceptions | Exceptions and decisions |
| Fraud Analyst | Alert, investigation, entity graph | Investigate, propose outcome | Assigned investigations, purpose logged | Manager approval for adverse outcome | All entity and evidence access |
| Risk Analyst | Risk cases and aggregate signals | Analyse patterns, propose tuning | Aggregate plus assigned risk cases | Manager approval for tuning change | Pattern queries |
| Customer Service Agent | Customer profile, support case, knowledge | Read after verification, resolve case, draft with AI | Verified contact scope | Specialist escalation for complaints and vulnerability | Customer data access and sends |
| Customer Service Manager | Support queue and quality | Assign, review, approve knowledge | Team scope | Compliance approval for regulated wording | Quality reviews |
| Finance Analyst | Payment, settlement queue, ledger | Prepare payment and refund, reconcile | Finance scope | Second person releases money | All money preparation |
| Finance Manager | Payments and finance reports | Release payment, sign off reports | Finance scope | Cannot release own preparation | Releases and sign offs |
| AI Engineer | Agent, prompt, RAG, evaluation, traces | Build in sandbox, propose release, operate incidents | AI platform scope, redacted customer data by default | Governance approval by risk tier for production | Releases, trace access, kill switch |
| ML Engineer | Model, dataset, training run | Prepare data, train candidate, benchmark | AI platform scope, consented redacted data | Promotion gate plus governance approval | Dataset and promotion actions |
| Data Analyst | Curated datasets and reports | Query approved views, build reports | Analytics layer masked | Approval to share sensitive reports | Queries and shares |
| Data Engineer | Pipeline, source, quality rule | Build and run pipelines, manage quality | Data platform scope | Approval for sensitive backfill | Pipeline changes and backfills |
| AI Governance Officer | AI inventory, assessment, control, approval | Assess, approve with reviewers, review | Governance scope, read AI metrics | Cannot approve own system | Approvals and conditions |
| Security Analyst | Security event, investigation, access logs | Investigate, contain within policy | Security scope | Manager approval for customer affecting containment | Containment actions |
| Security Manager | Security posture and incidents | Command incident, approve policy | Security scope | CISO for risk acceptance | Incident decisions |
| Compliance Officer | Decision samples, templates, complaints | Sample, approve wording, oversee complaints | Compliance read scope | Head approval for regulatory submissions | Sampling and template approvals |
| Internal Auditor | Audit events, user activity, AI audit | Read and export with approval | Read only audit scope | Approval for exports | Exports themselves audited |
| Operations Manager | Cross team queues and incidents | Coordinate, report | Operational dashboards, limited case read by need | No business decision override | Incident coordination actions |
| Head of Claims | Claims strategy and authority policy | Approve policy, view outcomes | Executive dashboards | Board or CEO for major policy | Policy approvals |
| Head of Underwriting | Appetite and underwriting policy | Approve appetite and exceptions policy | Executive dashboards | Board risk appetite alignment | Policy approvals |
| CIO | Platform and data strategy | Approve investment and data governance | Executive scope | Board for major investment | Approvals |
| CTO | Architecture and AI platform | Approve architecture and technical risk | Executive scope | Risk acceptance expiry required | Approvals |
| CISO | Security strategy and risk acceptance | Approve security policy and risk acceptance | Executive scope | Board reporting | Risk acceptances |
| Executive | Board reports and governance reports | Read, decide strategy | Aggregated only by default | Not applicable | Report access |
| System Administrator | User, role, policy, integration, flag | Manage under change control | Admin scope, no business decisions | Dual control for privileged grants | All admin changes |


## Separation of duties and toxic combinations

- Settlement proposer cannot approve the same settlement. Payment preparer cannot release the same payment.
- Template author cannot approve own customer wording. Prompt or model author cannot solely approve production release for high risk tiers.
- System administrator cannot hold claims, underwriting, fraud or finance decision rights in production.
- AI governance approver cannot approve own AI system. Auditor roles are read only with export approval.
- Fraud analyst proposing an adverse outcome cannot approve it. Underwriter cannot approve own appetite exception.
- Break glass access is time bound, dual approved, fully audited and reviewed after use.


## Agent permissions

Agents act only on behalf of a named user or a registered system task, inherit the narrower of user scope and agent allow list, and never hold standing write access to customer records, payments or communications send. Tool gateway policy checks every call with actor, agent, action, resource and attributes. Agent permissions are reviewed in the agent registry and in AI governance periodic review.


## Access lifecycle and review

| Stage | Process | Evidence |
| --- | --- | --- |
| Joiner | Manager request, role bundle by job, training completion where required, MFA enrolment | Request, approval, provisioning audit |
| Mover | Department or role change removes old access before new access activates, manager confirms | Change record, access diff, review date reset |
| Leaver | Access disabled on leaving date or immediately for cause, sessions revoked, ownership transferred | Disable audit, session revocation, handover record |
| Periodic review | Manager and resource owner recertify access, privileged roles more frequently, dormant access removed | Review completion, removals, exceptions with expiry |
| Exception grant | Time bound, reason, approver, automatic expiry, enhanced audit during grant | Grant record, expiry proof, usage review |


### Customer access rules

Customers access only their own records. Joint policy holders, authorised representatives, executors and power of attorney cases follow documented verification with scoped, time bound access and audit. Staff never use customer credentials. Assisted service records the staff actor and customer consent or authority basis for every action taken on behalf of a customer.

