# State Machines

Allowed transitions, guards and terminal rules for every major record type

InsureAI Enterprise planning pack. This document is a plan for a single insurance organisation. It does not claim that any system is built, deployed or in production. Targets are labelled PROPOSED where they are proposals. Example data is synthetic and seed identities use example.test addresses only.

State machines are enforced server side. The user interface shows only actions allowed from the current state for the signed in role, and the API rejects invalid transitions with the allowed transitions listed. Every transition writes an audit event with actor, reason where required and before and after state. AI agents can propose transitions only where a tool explicitly allows proposal. Consequential transitions require named human approval as stated in guards.


### Claim

| Field | Detail |
| --- | --- |
| States | Draft FNOL, Submitted, Triage, Awaiting Evidence, Under Investigation, Coverage Review, Settlement Proposed, Settlement Approved, Paid, Closed, Reopened, Declined Cover, Withdrawn |
| Allowed transitions | Submitted to Triage on assignment; Triage to Awaiting Evidence when blocking gap exists; Awaiting Evidence to Coverage Review when evidence complete or waived; Coverage Review to Settlement Proposed only with cover accepted or partial; Settlement Proposed to Approved only by approver within authority and not proposer; Approved to Paid only by finance release; Paid to Closed after customer letter; Closed to Reopened within reopen policy with manager approval; Any active state to Withdrawn at customer request with confirmation |
| Guards and rules | No settlement without cover decision; No closure with open tasks, unpaid approved settlement or unsent customer letter; Declined cover requires approved wording and appeal route |


### Policy

| Field | Detail |
| --- | --- |
| States | Quote, Pending Underwriting, Active, Renewal Offered, Renewed, Lapsed, Cancelled, Expired |
| Allowed transitions | Quote to Pending Underwriting on referral; Pending to Active on approval and payment arrangement; Active to Renewal Offered at renewal window; Renewal Offered to Renewed on acceptance and payment; Active to Cancelled with refund calculation; Renewal Offered to Lapsed after grace period and notices |
| Guards and rules | No active cover without underwriting decision where referral required; Cancellation wording and cooling off rules enforced |


### Underwriting Application

| Field | Detail |
| --- | --- |
| States | Draft, Submitted, Awaiting Information, In Review, Referred, Approved, Approved With Conditions, Declined, Escalated, Expired |
| Allowed transitions | Submitted to In Review on assignment; In Review to Awaiting Information on document request; In Review to Referred when rules refer; Referred to Approved or Declined by authorised reviewer; Any review state to Escalated for senior decision; Draft to Expired after inactivity notice |
| Guards and rules | Decline requires approved reason and wording; Approval with conditions lists conditions before policy activation |


### Payment

| Field | Detail |
| --- | --- |
| States | Intent Created, Pending Provider, Succeeded, Failed, Refund Prepared, Refund Approved, Refunded, Chargeback, Reconciled |
| Allowed transitions | Intent to Pending on provider handoff; Pending to Succeeded or Failed on signed webhook only; Succeeded to Refund Prepared by finance; Refund Prepared to Approved by second person; Approved to Refunded on provider confirmation; Succeeded to Reconciled on ledger match |
| Guards and rules | Client redirect never marks payment succeeded; Duplicate webhook deduplicated by event id |


### Fraud Investigation

| Field | Detail |
| --- | --- |
| States | Alert New, Triaged, Investigating, Awaiting Evidence, Outcome Proposed, Outcome Approved, Closed No Adverse Action, Closed Adverse Action, Risk Case Linked |
| Allowed transitions | Alert New to Triaged on assignment; Triaged to Investigating or dismissed with reason; Investigating to Outcome Proposed with evidence pack; Outcome Proposed to Approved by manager for adverse outcomes; Closed states feed signal quality |
| Guards and rules | Adverse action requires approval, customer impact assessment and probabilistic wording; Dismissal sampled for quality |


### Support Case

| Field | Detail |
| --- | --- |
| States | New, Triaged, In Progress, Awaiting Customer, Escalated, Resolved, Closed, Reopened |
| Allowed transitions | New to Triaged by priority and skill; In Progress to Awaiting Customer on information request; Any active state to Escalated with context; Resolved to Closed after confirmation or timeout notice; Closed to Reopened on customer reply within window |
| Guards and rules | Complaint flag forces complaints process and timeline; Vulnerability flag forces specialist routing options |


### AI Run

| Field | Detail |
| --- | --- |
| States | Queued, Context Assembly, Running, Awaiting Human Approval, Completed, Failed, Cancelled, Policy Denied, Timed Out |
| Allowed transitions | Queued to Context Assembly after policy check; Running to Awaiting Human Approval at consequential tool gate; Approval resumes, rejection ends run with reason; Any state to Cancelled by user or operations; Policy Denied is terminal for that tool path |
| Guards and rules | No tool executes without policy allow; Audit failure blocks consequential steps; Token and cost budgets enforced |


### AI Incident

| Field | Detail |
| --- | --- |
| States | Declared, Triaging, Contained, Remediating, Monitoring, Closed, Reopened |
| Allowed transitions | Declared to Triaging on owner assignment; Triaging to Contained when system restricted or disabled; Contained to Remediating with customer remediation plan; Remediating to Monitoring after fix and evaluation; Monitoring to Closed with governance approval |
| Guards and rules | Closure requires root cause, affected customer assessment and control or evaluation update |


### Security Incident

| Field | Detail |
| --- | --- |
| States | Detected, Triaging, Contained, Eradicating, Recovering, Closed, Lessons Recorded |
| Allowed transitions | Detected to Triaging on analyst assignment; Triaging to Contained on account, agent or integration restriction; Contained to Eradicating on root cause removal; Recovering to Closed after monitoring period; Closed to Lessons Recorded when actions assigned |
| Guards and rules | Customer affecting containment needs manager approval and communication plan |


### Data Pipeline Run

| Field | Detail |
| --- | --- |
| States | Scheduled, Extracting, Validating, Transforming, Loading, Quality Checking, Succeeded, Failed, Quarantined, Backfill Approved |
| Allowed transitions | Stages advance only on success; Validation failure quarantines bad records and may continue with owner alert by severity; Quality Checking failure marks dataset stale and alerts consumers; Failed run retry is idempotent by run key |
| Guards and rules | Sensitive backfill needs approval; Partial load never publishes as fresh |


### Governance Approval

| Field | Detail |
| --- | --- |
| States | Draft, In Review, Changes Requested, Approved, Approved With Conditions, Rejected, Expired, Review Due |
| Allowed transitions | Draft to In Review on complete evidence checklist; Reviewers decide independently; Conditions must be tracked to closure or expiry; Approved to Review Due at review date; Expired blocks new production use until renewed |
| Guards and rules | High residual risk needs executive risk acceptance with expiry; Approver cannot approve own system |


## General transition rules

- No direct database state edits in production. Corrections use compensating transitions with reason and audit.
- Timeouts and expiries are explicit transitions driven by scheduled jobs with customer or owner notification.
- Concurrent update conflicts return 409 with current state so the user can refresh without losing entered work.
- Terminal states are read only except reopen transitions stated in each machine, which require approval and reason.
- State history is queryable for audit, analytics and customer timeline views with visibility rules per audience.


## Transition testing and audit

Every allowed transition has a positive test, every guard has a negative test, and every terminal state has a read only test except stated reopen paths. Transition tests run at API level with role variations from the permission matrix. Audit verification samples transitions and reconstructs actor, reason, approval and before and after state.

| Machine | Critical guard tests |
| --- | --- |
| Claim | No settlement without cover decision; No closure with open tasks, unpaid approved settlement or unsent customer letter; Declined cover requires approved wording and appeal route |
| Policy | No active cover without underwriting decision where referral required; Cancellation wording and cooling off rules enforced |
| Underwriting Application | Decline requires approved reason and wording; Approval with conditions lists conditions before policy activation |
| Payment | Client redirect never marks payment succeeded; Duplicate webhook deduplicated by event id |
| Fraud Investigation | Adverse action requires approval, customer impact assessment and probabilistic wording; Dismissal sampled for quality |
| Support Case | Complaint flag forces complaints process and timeline; Vulnerability flag forces specialist routing options |
| AI Run | No tool executes without policy allow; Audit failure blocks consequential steps; Token and cost budgets enforced |
| AI Incident | Closure requires root cause, affected customer assessment and control or evaluation update |
| Security Incident | Customer affecting containment needs manager approval and communication plan |
| Data Pipeline Run | Sensitive backfill needs approval; Partial load never publishes as fresh |
| Governance Approval | High residual risk needs executive risk acceptance with expiry; Approver cannot approve own system |

