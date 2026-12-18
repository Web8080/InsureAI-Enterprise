# User Workflows and Wireframes

Step flows with decision, approval and error paths, plus low fidelity wireframes for every major workflow

InsureAI Enterprise planning pack. This document is a plan for a single insurance organisation. It does not claim that any system is built, deployed or in production. Targets are labelled PROPOSED where they are proposals. Example data is synthetic and seed identities use example.test addresses only.


## How to read this document

Each workflow states actor, goal, ordered steps, decision and approval points, error paths and the screens involved. A low fidelity wireframe follows each workflow showing navigation, hierarchy, components, actions, data, and decision and approval points. Wireframes are structural only. Visual design follows the design system in the screen specification. Customer workflows WF-001 to WF-013 cover registration, login, MFA, viewing a policy, downloading a policy, making a payment, reporting a claim, uploading evidence, tracking a claim, responding to a request, messaging support, updating profile and managing security. Staff workflows cover claims, underwriting, fraud, AI engineering, data engineering, AI governance, security, customer service, finance, compliance and audit, administration, executive reporting and AI incident management.


### WF-001 Customer registration

| Field | Detail |
| --- | --- |
| Actor | Customer |
| Goal | Create a verified account linked to policy records |
| Screens | UI-011 UI-012 UI-023 |
| Key components | Form, consent panel, verification code entry, progress indicator |


#### Step flow

1. Enter details and consents.
2. Verify email code.
3. Identity match to policy.
4. Set MFA prompt.
5. Land on dashboard.


#### Decision and approval points

Duplicate account found offers recovery; Identity match uncertain routes to assisted verification.


#### Error and exception paths

Expired code resend; Mismatch shows assisted route without revealing record details.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-001  Customer registration                       
| Actor: Customer                                                    
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Create a verified account linked to po
| - My queue / records |                                           |
| - Step 1             | [1] Enter details and consents            
| - Step 2             | [2] Verify email code                     
| - Step 3             | [3] Identity match to policy              
| - Step 4             | [4] Set MFA prompt                        
| - Step 5             | [5] Land on dashboard                     
| - Messages           |                                           |
| - Help               | Components: Form, consent panel, verificati
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Duplicate account found offers recovery; Iden
| ERROR PATH: Expired code resend; Mismatch shows assisted route wit
| SCREENS: UI-011 UI-012 UI-023                                     
+------------------------------------------------------------------+
```


### WF-002 Customer login

| Field | Detail |
| --- | --- |
| Actor | Customer |
| Goal | Sign in securely and reach intended page |
| Screens | UI-013 UI-015 UI-022 |
| Key components | Login form, MFA code entry, help links |


#### Step flow

1. Enter email and password.
2. Risk check.
3. MFA if required.
4. Redirect to intended page or dashboard.


#### Decision and approval points

New device or sensitive destination triggers step up MFA.


#### Error and exception paths

Lockout after repeated failures with recovery route; Generic error for wrong credentials.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-002  Customer login                              
| Actor: Customer                                                    
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Sign in securely and reach intended pa
| - My queue / records |                                           |
| - Step 1             | [1] Enter email and password              
| - Step 2             | [2] Risk check                            
| - Step 3             | [3] MFA if required                       
| - Step 4             | [4] Redirect to intended page or dashboard
| - Messages           |                                           |
| - Help               | Components: Login form, MFA code entry, hel
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: New device or sensitive destination triggers 
| ERROR PATH: Lockout after repeated failures with recovery route; G
| SCREENS: UI-013 UI-015 UI-022                                     
+------------------------------------------------------------------+
```


### WF-003 MFA setup and verification

| Field | Detail |
| --- | --- |
| Actor | Customer and Staff |
| Goal | Enrol and use a second factor |
| Screens | UI-014 UI-015 UI-020 |
| Key components | Method selector, QR panel, recovery codes panel |


#### Step flow

1. Choose method.
2. Scan QR or register key.
3. Confirm code.
4. Save recovery codes.
5. Verify on login and sensitive actions.


#### Decision and approval points

Sensitive action requires fresh verification within time window.


#### Error and exception paths

Lost factor uses recovery code then re enrolment with identity check.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-003  MFA setup and verification                  
| Actor: Customer and Staff                                          
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Enrol and use a second factor         
| - My queue / records |                                           |
| - Step 1             | [1] Choose method                         
| - Step 2             | [2] Scan QR or register key               
| - Step 3             | [3] Confirm code                          
| - Step 4             | [4] Save recovery codes                   
| - Step 5             | [5] Verify on login and sensitive actions 
| - Messages           |                                           |
| - Help               | Components: Method selector, QR panel, reco
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Sensitive action requires fresh verification 
| ERROR PATH: Lost factor uses recovery code then re enrolment with 
| SCREENS: UI-014 UI-015 UI-020                                     
+------------------------------------------------------------------+
```


### WF-004 View policy

| Field | Detail |
| --- | --- |
| Actor | Customer |
| Goal | Understand cover, limits and excess |
| Screens | UI-027 UI-028 |
| Key components | Policy cards, cover table, excess callout |


#### Step flow

1. Open My Policies.
2. Select policy.
3. Read cover sections.
4. Check endorsements and renewal.


#### Decision and approval points

Renewal due shows renewal panel and actions.


#### Error and exception paths

Policy not found in account offers linking help.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-004  View policy                                 
| Actor: Customer                                                    
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Understand cover, limits and excess   
| - My queue / records |                                           |
| - Step 1             | [1] Open My Policies                      
| - Step 2             | [2] Select policy                         
| - Step 3             | [3] Read cover sections                   
| - Step 4             | [4] Check endorsements and renewal        
| - Messages           |                                           |
| - Help               | Components: Policy cards, cover table, exce
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Renewal due shows renewal panel and actions  
| ERROR PATH: Policy not found in account offers linking help       
| SCREENS: UI-027 UI-028                                            
+------------------------------------------------------------------+
```


### WF-005 Download policy document

| Field | Detail |
| --- | --- |
| Actor | Customer |
| Goal | Obtain schedule, certificate or wording |
| Screens | UI-029 |
| Key components | Document list, version badges, download buttons |


#### Step flow

1. Open Policy Documents.
2. Filter type.
3. Download.
4. Download audited.


#### Decision and approval points

Paper copy offered for accessibility need.


#### Error and exception paths

Document generation failure offers retry and support route.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-005  Download policy document                    
| Actor: Customer                                                    
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Obtain schedule, certificate or wordin
| - My queue / records |                                           |
| - Step 1             | [1] Open Policy Documents                 
| - Step 2             | [2] Filter type                           
| - Step 3             | [3] Download                              
| - Step 4             | [4] Download audited                      
| - Messages           |                                           |
| - Help               | Components: Document list, version badges, 
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Paper copy offered for accessibility need    
| ERROR PATH: Document generation failure offers retry and support r
| SCREENS: UI-029                                                   
+------------------------------------------------------------------+
```


### WF-006 Make payment

| Field | Detail |
| --- | --- |
| Actor | Customer |
| Goal | Pay premium due safely |
| Screens | UI-030 UI-031 |
| Key components | Balance summary, payment panel, receipt link |


#### Step flow

1. Open Payments.
2. Review amount and allocation.
3. Pay via provider hosted fields.
4. Confirmation and receipt.


#### Decision and approval points

Failed payment offers retry and alternative method guidance.


#### Error and exception paths

Provider timeout shows pending state, never double charge instruction.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-006  Make payment                                
| Actor: Customer                                                    
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Pay premium due safely                
| - My queue / records |                                           |
| - Step 1             | [1] Open Payments                         
| - Step 2             | [2] Review amount and allocation          
| - Step 3             | [3] Pay via provider hosted fields        
| - Step 4             | [4] Confirmation and receipt              
| - Messages           |                                           |
| - Help               | Components: Balance summary, payment panel,
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Failed payment offers retry and alternative m
| ERROR PATH: Provider timeout shows pending state, never double cha
| SCREENS: UI-030 UI-031                                            
+------------------------------------------------------------------+
```


### WF-007 Report claim FNOL

| Field | Detail |
| --- | --- |
| Actor | Customer |
| Goal | Submit a complete first notification of loss |
| Screens | UI-037 UI-038 UI-039 UI-040 UI-041 UI-042 UI-043 |
| Key components | Stepper, forms, evidence upload, review summary, confirmation panel |


#### Step flow

1. Choose claim type and policy.
2. Step 1 incident.
3. Step 2 damage.
4. Step 3 evidence.
5. Step 4 declarations.
6. Review.
7. Submit.
8. Confirmation with reference.


#### Decision and approval points

Emergency or injury routes to phone help; Possible fraud signal never shown to customer as accusation.


#### Error and exception paths

Draft saved on interruption; Validation highlights missing fields per step.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-007  Report claim FNOL                           
| Actor: Customer                                                    
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Submit a complete first notification o
| - My queue / records |                                           |
| - Step 1             | [1] Choose claim type and policy          
| - Step 2             | [2] Step 1 incident                       
| - Step 3             | [3] Step 2 damage                         
| - Step 4             | [4] Step 3 evidence                       
| - Step 5             | [5] Step 4 declarations                   
| - Step 6             | [6] Review                                
| - Messages           |                                           |
| - Help               | Components: Stepper, forms, evidence upload
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Emergency or injury routes to phone help; Pos
| ERROR PATH: Draft saved on interruption; Validation highlights mis
| SCREENS: UI-037 UI-038 UI-039 UI-040 UI-041 UI-042 UI-043         
+------------------------------------------------------------------+
```


### WF-008 Upload evidence

| Field | Detail |
| --- | --- |
| Actor | Customer |
| Goal | Add evidence to an open claim |
| Screens | UI-036 UI-035 |
| Key components | Upload zone, progress list, category selector |


#### Step flow

1. Open claim.
2. Upload files with category.
3. Scan and integrity check.
4. Confirmation in document list.


#### Decision and approval points

Large or unsupported file gives conversion guidance.


#### Error and exception paths

Scan failure quarantines file and notifies handler, customer asked to re upload.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-008  Upload evidence                             
| Actor: Customer                                                    
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Add evidence to an open claim         
| - My queue / records |                                           |
| - Step 1             | [1] Open claim                            
| - Step 2             | [2] Upload files with category            
| - Step 3             | [3] Scan and integrity check              
| - Step 4             | [4] Confirmation in document list         
| - Messages           |                                           |
| - Help               | Components: Upload zone, progress list, cat
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Large or unsupported file gives conversion gu
| ERROR PATH: Scan failure quarantines file and notifies handler, cu
| SCREENS: UI-036 UI-035                                            
+------------------------------------------------------------------+
```


### WF-009 Track claim

| Field | Detail |
| --- | --- |
| Actor | Customer |
| Goal | Know status, next step and owner |
| Screens | UI-032 UI-033 UI-034 |
| Key components | Status card, next action panel, timeline |


#### Step flow

1. Open My Claims.
2. Open claim.
3. Read status and next action.
4. View timeline.


#### Decision and approval points

Customer action required is highlighted with due date.


#### Error and exception paths

Stale status shows last updated and contact route.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-009  Track claim                                 
| Actor: Customer                                                    
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Know status, next step and owner      
| - My queue / records |                                           |
| - Step 1             | [1] Open My Claims                        
| - Step 2             | [2] Open claim                            
| - Step 3             | [3] Read status and next action           
| - Step 4             | [4] View timeline                         
| - Messages           |                                           |
| - Help               | Components: Status card, next action panel,
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Customer action required is highlighted with 
| ERROR PATH: Stale status shows last updated and contact route     
| SCREENS: UI-032 UI-033 UI-034                                     
+------------------------------------------------------------------+
```


### WF-010 Respond to information request

| Field | Detail |
| --- | --- |
| Actor | Customer |
| Goal | Answer handler request completely |
| Screens | UI-026 UI-034 UI-036 UI-045 |
| Key components | Request panel, upload, message box, due date |


#### Step flow

1. Open notification or timeline request.
2. Read what is needed and why.
3. Upload or message.
4. Submit.
5. Handler notified.


#### Decision and approval points

Partial response allowed with explanation field.


#### Error and exception paths

Deadline passed shows handler contact and consequence in plain language.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-010  Respond to information request              
| Actor: Customer                                                    
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Answer handler request completely     
| - My queue / records |                                           |
| - Step 1             | [1] Open notification or timeline request 
| - Step 2             | [2] Read what is needed and why           
| - Step 3             | [3] Upload or message                     
| - Step 4             | [4] Submit                                
| - Step 5             | [5] Handler notified                      
| - Messages           |                                           |
| - Help               | Components: Request panel, upload, message 
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Partial response allowed with explanation fie
| ERROR PATH: Deadline passed shows handler contact and consequence 
| SCREENS: UI-026 UI-034 UI-036 UI-045                              
+------------------------------------------------------------------+
```


### WF-011 Message support

| Field | Detail |
| --- | --- |
| Actor | Customer |
| Goal | Get help in secure messaging |
| Screens | UI-044 UI-045 UI-046 |
| Key components | Conversation list, thread, reply box |


#### Step flow

1. Open Messages.
2. Start or continue conversation.
3. Attach file if needed.
4. Send.
5. Notification on reply.


#### Decision and approval points

Complaint wording routes to complaints process with acknowledgement.


#### Error and exception paths

Attachment scan failure explained with retry.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-011  Message support                             
| Actor: Customer                                                    
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Get help in secure messaging          
| - My queue / records |                                           |
| - Step 1             | [1] Open Messages                         
| - Step 2             | [2] Start or continue conversation        
| - Step 3             | [3] Attach file if needed                 
| - Step 4             | [4] Send                                  
| - Step 5             | [5] Notification on reply                 
| - Messages           |                                           |
| - Help               | Components: Conversation list, thread, repl
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Complaint wording routes to complaints proces
| ERROR PATH: Attachment scan failure explained with retry          
| SCREENS: UI-044 UI-045 UI-046                                     
+------------------------------------------------------------------+
```


### WF-012 Update profile

| Field | Detail |
| --- | --- |
| Actor | Customer |
| Goal | Keep contact details current |
| Screens | UI-024 |
| Key components | Profile form, verification prompts |


#### Step flow

1. Edit profile.
2. Verify changed email or phone.
3. Confirmation to old and new contact.


#### Decision and approval points

Address change may trigger underwriting referral for some products, explained before save.


#### Error and exception paths

Verification failure leaves old value active.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-012  Update profile                              
| Actor: Customer                                                    
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Keep contact details current          
| - My queue / records |                                           |
| - Step 1             | [1] Edit profile                          
| - Step 2             | [2] Verify changed email or phone         
| - Step 3             | [3] Confirmation to old and new contact   
| - Messages           |                                           |
| - Help               | Components: Profile form, verification prom
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Address change may trigger underwriting refer
| ERROR PATH: Verification failure leaves old value active          
| SCREENS: UI-024                                                   
+------------------------------------------------------------------+
```


### WF-013 Manage security

| Field | Detail |
| --- | --- |
| Actor | Customer |
| Goal | Control password, MFA and sessions |
| Screens | UI-025 UI-018 |
| Key components | Security panels, session list, revoke controls |


#### Step flow

1. Open Security Settings.
2. Change password or MFA.
3. Review sessions.
4. Revoke unknown session.


#### Decision and approval points

Password change revokes other sessions by default with notice.


#### Error and exception paths

Unknown session revocation prompts password change and support contact.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-013  Manage security                             
| Actor: Customer                                                    
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Control password, MFA and sessions    
| - My queue / records |                                           |
| - Step 1             | [1] Open Security Settings                
| - Step 2             | [2] Change password or MFA                
| - Step 3             | [3] Review sessions                       
| - Step 4             | [4] Revoke unknown session                
| - Messages           |                                           |
| - Help               | Components: Security panels, session list, 
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Password change revokes other sessions by def
| ERROR PATH: Unknown session revocation prompts password change and
| SCREENS: UI-025 UI-018                                            
+------------------------------------------------------------------+
```


### WF-014 Claims handler end to end

| Field | Detail |
| --- | --- |
| Actor | Claims Handler |
| Goal | Decide and settle a claim fairly |
| Screens | UI-048 UI-050 UI-055 UI-057 UI-058 UI-063 UI-064 UI-065 |
| Key components | Queue table, claim workspace, citation panel, approval controls |


#### Step flow

1. Triage queue.
2. Open claim.
3. Review AI summary with citations.
4. Coverage analysis.
5. Request missing evidence.
6. Investigate if needed.
7. Propose settlement.
8. Approval.
9. Finance handoff.
10. Closure letter.


#### Decision and approval points

Cover ambiguous escalates; Settlement above authority needs manager; Fraud signal routes to fraud review without delaying honest claim handling steps that are safe.


#### Error and exception paths

Evidence conflict flagged for human judgement; AI output rejected and logged as feedback.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-014  Claims handler end to end                   
| Actor: Claims Handler                                              
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Decide and settle a claim fairly      
| - My queue / records |                                           |
| - Step 1             | [1] Triage queue                          
| - Step 2             | [2] Open claim                            
| - Step 3             | [3] Review AI summary with citations      
| - Step 4             | [4] Coverage analysis                     
| - Step 5             | [5] Request missing evidence              
| - Step 6             | [6] Investigate if needed                 
| - Messages           |                                           |
| - Help               | Components: Queue table, claim workspace, c
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Cover ambiguous escalates; Settlement above a
| ERROR PATH: Evidence conflict flagged for human judgement; AI outp
| SCREENS: UI-048 UI-050 UI-055 UI-057 UI-058 UI-063 UI-064 UI-065  
+------------------------------------------------------------------+
```


### WF-015 Underwriter decision

| Field | Detail |
| --- | --- |
| Actor | Underwriter |
| Goal | Approve, condition, decline or escalate an application |
| Screens | UI-067 UI-068 UI-070 UI-072 UI-074 UI-075 UI-076 UI-077 UI-078 |
| Key components | Application workspace, risk table, recommendation panel, decision controls |


#### Step flow

1. Open application.
2. Review risk and documents.
3. Check rule trace.
4. Review AI analysis.
5. Decide within authority or escalate.
6. Customer wording approved.


#### Decision and approval points

Borderline or high value needs senior review; Decline requires approved reason set.


#### Error and exception paths

Missing documents pause decision with applicant request.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-015  Underwriter decision                        
| Actor: Underwriter                                                 
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Approve, condition, decline or escalat
| - My queue / records |                                           |
| - Step 1             | [1] Open application                      
| - Step 2             | [2] Review risk and documents             
| - Step 3             | [3] Check rule trace                      
| - Step 4             | [4] Review AI analysis                    
| - Step 5             | [5] Decide within authority or escalate   
| - Step 6             | [6] Customer wording approved             
| - Messages           |                                           |
| - Help               | Components: Application workspace, risk tab
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Borderline or high value needs senior review;
| ERROR PATH: Missing documents pause decision with applicant reques
| SCREENS: UI-067 UI-068 UI-070 UI-072 UI-074 UI-075 UI-076 UI-077 U
+------------------------------------------------------------------+
```


### WF-016 Fraud investigation

| Field | Detail |
| --- | --- |
| Actor | Fraud Analyst |
| Goal | Investigate signals fairly to a probabilistic outcome |
| Screens | UI-080 UI-081 UI-082 UI-083 UI-087 |
| Key components | Alert table, signal breakdown, evidence board, decision panel |


#### Step flow

1. Triage alert.
2. Review signal reasons.
3. Open investigation.
4. Gather evidence.
5. Entity analysis.
6. Propose outcome.
7. Approval for adverse outcome.
8. Feedback to signal quality.


#### Decision and approval points

Evidence weak closes with no adverse action; Organised pattern opens risk case.


#### Error and exception paths

Customer impact check before any adverse step; Language guardrail blocks certainty wording.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-016  Fraud investigation                         
| Actor: Fraud Analyst                                               
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Investigate signals fairly to a probab
| - My queue / records |                                           |
| - Step 1             | [1] Triage alert                          
| - Step 2             | [2] Review signal reasons                 
| - Step 3             | [3] Open investigation                    
| - Step 4             | [4] Gather evidence                       
| - Step 5             | [5] Entity analysis                       
| - Step 6             | [6] Propose outcome                       
| - Messages           |                                           |
| - Help               | Components: Alert table, signal breakdown, 
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Evidence weak closes with no adverse action; 
| ERROR PATH: Customer impact check before any adverse step; Languag
| SCREENS: UI-080 UI-081 UI-082 UI-083 UI-087                       
+------------------------------------------------------------------+
```


### WF-017 AI engineer release

| Field | Detail |
| --- | --- |
| Actor | AI Engineer |
| Goal | Ship an agent, prompt or model change safely |
| Screens | UI-106 UI-113 UI-122 UI-124 UI-130 UI-131 |
| Key components | Registry tables, evaluation results, trace explorer, rollout controls |


#### Step flow

1. Draft change in sandbox.
2. Run evaluation suite.
3. Security and injection tests.
4. Governance approval where risk tier requires.
5. Staged rollout.
6. Monitor traces and overrides.
7. Rollback if regression.


#### Decision and approval points

Evaluation below proposed threshold blocks release; High risk tier needs governance approval.


#### Error and exception paths

Production regression triggers kill switch and incident process.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-017  AI engineer release                         
| Actor: AI Engineer                                                 
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Ship an agent, prompt or model change 
| - My queue / records |                                           |
| - Step 1             | [1] Draft change in sandbox               
| - Step 2             | [2] Run evaluation suite                  
| - Step 3             | [3] Security and injection tests          
| - Step 4             | [4] Governance approval where risk tier re
| - Step 5             | [5] Staged rollout                        
| - Step 6             | [6] Monitor traces and overrides          
| - Messages           |                                           |
| - Help               | Components: Registry tables, evaluation res
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Evaluation below proposed threshold blocks re
| ERROR PATH: Production regression triggers kill switch and inciden
| SCREENS: UI-106 UI-113 UI-122 UI-124 UI-130 UI-131                
+------------------------------------------------------------------+
```


### WF-018 Data engineer pipeline change

| Field | Detail |
| --- | --- |
| Actor | Data Engineer |
| Goal | Change a pipeline without breaking consumers |
| Screens | UI-174 UI-175 UI-176 UI-177 UI-180 |
| Key components | Pipeline table, stage timeline, quality results, lineage graph |


#### Step flow

1. Edit definition in branch.
2. Contract and quality tests.
3. Lineage impact analysis.
4. Review.
5. Deploy.
6. Monitor freshness and quality.


#### Decision and approval points

Breaking schema change needs consumer owner approval and versioning.


#### Error and exception paths

Run failure quarantines bad records and alerts owners before SLA breach.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-018  Data engineer pipeline change               
| Actor: Data Engineer                                               
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Change a pipeline without breaking con
| - My queue / records |                                           |
| - Step 1             | [1] Edit definition in branch             
| - Step 2             | [2] Contract and quality tests            
| - Step 3             | [3] Lineage impact analysis               
| - Step 4             | [4] Review                                
| - Step 5             | [5] Deploy                                
| - Step 6             | [6] Monitor freshness and quality         
| - Messages           |                                           |
| - Help               | Components: Pipeline table, stage timeline,
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Breaking schema change needs consumer owner a
| ERROR PATH: Run failure quarantines bad records and alerts owners 
| SCREENS: UI-174 UI-175 UI-176 UI-177 UI-180                       
+------------------------------------------------------------------+
```


### WF-019 AI governance approval

| Field | Detail |
| --- | --- |
| Actor | AI Governance Officer |
| Goal | Approve an AI system with conditions and review date |
| Screens | UI-148 UI-149 UI-150 UI-151 UI-152 UI-153 |
| Key components | Assessment forms, control table, approval checklist |


#### Step flow

1. Intake use case.
2. Risk assessment.
3. Impact assessment.
4. Controls evidence.
5. Multi reviewer approval.
6. Conditions tracked.
7. Periodic review scheduled.


#### Decision and approval points

High residual risk requires executive risk acceptance with expiry or rejection.


#### Error and exception paths

Missing evidence returns to owner with checklist, clock paused transparently.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-019  AI governance approval                      
| Actor: AI Governance Officer                                       
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Approve an AI system with conditions a
| - My queue / records |                                           |
| - Step 1             | [1] Intake use case                       
| - Step 2             | [2] Risk assessment                       
| - Step 3             | [3] Impact assessment                     
| - Step 4             | [4] Controls evidence                     
| - Step 5             | [5] Multi reviewer approval               
| - Step 6             | [6] Conditions tracked                    
| - Messages           |                                           |
| - Help               | Components: Assessment forms, control table
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: High residual risk requires executive risk ac
| ERROR PATH: Missing evidence returns to owner with checklist, cloc
| SCREENS: UI-148 UI-149 UI-150 UI-151 UI-152 UI-153                
+------------------------------------------------------------------+
```


### WF-020 Security incident response

| Field | Detail |
| --- | --- |
| Actor | Security Analyst |
| Goal | Contain and eradicate a security or AI attack |
| Screens | UI-157 UI-158 UI-161 UI-162 UI-163 UI-165 |
| Key components | Event table, context panel, containment checklist |


#### Step flow

1. Triage event.
2. Correlate related events.
3. Contain account, agent or integration.
4. Investigate.
5. Eradicate.
6. Recover.
7. Lessons and detection tuning.


#### Decision and approval points

Prompt injection source quarantined; Tool abuse disables agent pending review.


#### Error and exception paths

Containment that affects customers needs manager approval and customer communication plan.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-020  Security incident response                  
| Actor: Security Analyst                                            
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Contain and eradicate a security or AI
| - My queue / records |                                           |
| - Step 1             | [1] Triage event                          
| - Step 2             | [2] Correlate related events              
| - Step 3             | [3] Contain account, agent or integration 
| - Step 4             | [4] Investigate                           
| - Step 5             | [5] Eradicate                             
| - Step 6             | [6] Recover                               
| - Messages           |                                           |
| - Help               | Components: Event table, context panel, con
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Prompt injection source quarantined; Tool abu
| ERROR PATH: Containment that affects customers needs manager appro
| SCREENS: UI-157 UI-158 UI-161 UI-162 UI-163 UI-165                
+------------------------------------------------------------------+
```


### WF-021 Customer service resolution

| Field | Detail |
| --- | --- |
| Actor | Customer Service Agent |
| Goal | Resolve a contact first time where possible |
| Screens | UI-090 UI-091 UI-092 UI-094 UI-095 UI-096 UI-097 |
| Key components | Search, profile panels, case workspace, AI assistant panel |


#### Step flow

1. Verify identity.
2. Open customer profile.
3. Review history.
4. Use knowledge and AI draft.
5. Act or raise case.
6. Confirm resolution.
7. Follow up task if promised.


#### Decision and approval points

Complaint, vulnerability or bereavement escalates to specialist.


#### Error and exception paths

Identity cannot be verified limits disclosure and offers alternative verification.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-021  Customer service resolution                 
| Actor: Customer Service Agent                                      
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Resolve a contact first time where pos
| - My queue / records |                                           |
| - Step 1             | [1] Verify identity                       
| - Step 2             | [2] Open customer profile                 
| - Step 3             | [3] Review history                        
| - Step 4             | [4] Use knowledge and AI draft            
| - Step 5             | [5] Act or raise case                     
| - Step 6             | [6] Confirm resolution                    
| - Messages           |                                           |
| - Help               | Components: Search, profile panels, case wo
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Complaint, vulnerability or bereavement escal
| ERROR PATH: Identity cannot be verified limits disclosure and offe
| SCREENS: UI-090 UI-091 UI-092 UI-094 UI-095 UI-096 UI-097         
+------------------------------------------------------------------+
```


### WF-022 Finance settlement release

| Field | Detail |
| --- | --- |
| Actor | Finance Analyst and Manager |
| Goal | Pay approved settlements accurately under dual control |
| Screens | UI-101 UI-099 UI-100 |
| Key components | Settlement table, verification badges, release controls |


#### Step flow

1. Review settlement queue.
2. Verify payee and limits.
3. Prepare instruction.
4. Second person releases.
5. Provider confirmation.
6. Reconciliation.


#### Decision and approval points

Payee change since approval returns to claims for re verification.


#### Error and exception paths

Provider failure holds payment and alerts, never re releases blindly.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-022  Finance settlement release                  
| Actor: Finance Analyst and Manager                                 
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Pay approved settlements accurately un
| - My queue / records |                                           |
| - Step 1             | [1] Review settlement queue               
| - Step 2             | [2] Verify payee and limits               
| - Step 3             | [3] Prepare instruction                   
| - Step 4             | [4] Second person releases                
| - Step 5             | [5] Provider confirmation                 
| - Step 6             | [6] Reconciliation                        
| - Messages           |                                           |
| - Help               | Components: Settlement table, verification 
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Payee change since approval returns to claims
| ERROR PATH: Provider failure holds payment and alerts, never re re
| SCREENS: UI-101 UI-099 UI-100                                     
+------------------------------------------------------------------+
```


### WF-023 Compliance and audit review

| Field | Detail |
| --- | --- |
| Actor | Compliance Officer and Internal Auditor |
| Goal | Sample decisions and reconstruct actions |
| Screens | UI-167 UI-168 UI-170 UI-171 |
| Key components | Audit search, event detail, hash chain panel |


#### Step flow

1. Define sample.
2. Search audit.
3. Open events and AI runs.
4. Check approvals and wording versions.
5. Record findings.
6. Track remediation.


#### Decision and approval points

Finding of unfair outcome triggers customer remediation review.


#### Error and exception paths

Audit gap itself raised as control finding.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-023  Compliance and audit review                 
| Actor: Compliance Officer and Internal Auditor                     
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Sample decisions and reconstruct actio
| - My queue / records |                                           |
| - Step 1             | [1] Define sample                         
| - Step 2             | [2] Search audit                          
| - Step 3             | [3] Open events and AI runs               
| - Step 4             | [4] Check approvals and wording versions  
| - Step 5             | [5] Record findings                       
| - Step 6             | [6] Track remediation                     
| - Messages           |                                           |
| - Help               | Components: Audit search, event detail, has
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Finding of unfair outcome triggers customer r
| ERROR PATH: Audit gap itself raised as control finding            
| SCREENS: UI-167 UI-168 UI-170 UI-171                              
+------------------------------------------------------------------+
```


### WF-024 Administration access change

| Field | Detail |
| --- | --- |
| Actor | System Administrator |
| Goal | Grant least privilege access safely |
| Screens | UI-196 UI-197 UI-198 UI-200 |
| Key components | User table, role assignment, policy simulation |


#### Step flow

1. Receive approved request.
2. Simulate policy.
3. Assign role with dual control for privileged roles.
4. Notify user and manager.
5. Schedule access review.


#### Decision and approval points

Privileged or toxic combination requires security approval.


#### Error and exception paths

Simulation shows unintended access blocks change.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-024  Administration access change                
| Actor: System Administrator                                        
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Grant least privilege access safely   
| - My queue / records |                                           |
| - Step 1             | [1] Receive approved request              
| - Step 2             | [2] Simulate policy                       
| - Step 3             | [3] Assign role with dual control for priv
| - Step 4             | [4] Notify user and manager               
| - Step 5             | [5] Schedule access review                
| - Messages           |                                           |
| - Help               | Components: User table, role assignment, po
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Privileged or toxic combination requires secu
| ERROR PATH: Simulation shows unintended access blocks change      
| SCREENS: UI-196 UI-197 UI-198 UI-200                              
+------------------------------------------------------------------+
```


### WF-025 Executive and board reporting

| Field | Detail |
| --- | --- |
| Actor | Executive |
| Goal | Oversee performance, risk and AI impact honestly |
| Screens | UI-185 UI-186 UI-190 UI-155 |
| Key components | KPI cards, trend charts, freshness badge |


#### Step flow

1. Open analytics dashboard.
2. Review headline metrics with definitions.
3. Drill into domain.
4. Read governance and incident reports.
5. Record decisions.


#### Decision and approval points

Metric movement without definition change noted; Proposed targets labelled.


#### Error and exception paths

Stale data badge blocks confident reporting until refreshed.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-025  Executive and board reporting               
| Actor: Executive                                                   
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Oversee performance, risk and AI impac
| - My queue / records |                                           |
| - Step 1             | [1] Open analytics dashboard              
| - Step 2             | [2] Review headline metrics with definitio
| - Step 3             | [3] Drill into domain                     
| - Step 4             | [4] Read governance and incident reports  
| - Step 5             | [5] Record decisions                      
| - Messages           |                                           |
| - Help               | Components: KPI cards, trend charts, freshn
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Metric movement without definition change not
| ERROR PATH: Stale data badge blocks confident reporting until refr
| SCREENS: UI-185 UI-186 UI-190 UI-155                              
+------------------------------------------------------------------+
```


### WF-026 AI incident management

| Field | Detail |
| --- | --- |
| Actor | AI Engineer and Governance Officer |
| Goal | Contain AI harm and remediate affected customers |
| Screens | UI-144 UI-145 UI-154 |
| Key components | Incident table, timeline, containment actions, affected runs list |


#### Step flow

1. Detect via monitoring or report.
2. Declare incident.
3. Contain system or feature.
4. Identify affected runs and customers.
5. Remediate.
6. Root cause.
7. Evaluation and control updates.
8. Closure approval.


#### Decision and approval points

Customer adverse impact triggers compliance assessment and notification decision.


#### Error and exception paths

Containment degrades to human only process with customer messaging.


#### Low fidelity wireframe

```
+------------------------------------------------------------------+
| InsureAI  WF-026  AI incident management                      
| Actor: AI Engineer and Governance Officer                          
+----------------------+-------------------------------------------+
| NAVIGATION           | MAIN WORKSPACE                            |
| - Dashboard          | Goal: Contain AI harm and remediate affected
| - My queue / records |                                           |
| - Step 1             | [1] Detect via monitoring or report       
| - Step 2             | [2] Declare incident                      
| - Step 3             | [3] Contain system or feature             
| - Step 4             | [4] Identify affected runs and customers  
| - Step 5             | [5] Remediate                             
| - Step 6             | [6] Root cause                            
| - Messages           |                                           |
| - Help               | Components: Incident table, timeline, conta
+----------------------+-------------------------------------------+
| DECISION / APPROVAL: Customer adverse impact triggers compliance a
| ERROR PATH: Containment degrades to human only process with custom
| SCREENS: UI-144 UI-145 UI-154                                     
+------------------------------------------------------------------+
```


## Cross workflow rules

- Every workflow that changes a record writes an audit event with actor, action, resource, outcome and reason where a decision is made.
- Every AI assisted step shows citations and uncertainty, records the AI run reference and requires human acceptance before the output enters the business record.
- Every customer adverse decision shows reason, evidence summary in plain language, appeal or contact route and timescale.
- Every workflow has a degraded mode: if AI, analytics or a provider is unavailable, the human process continues and the customer is told what to expect.
- Session expiry, validation failure and partial failure never silently lose entered work. Drafts are saved and unsent items are clearly marked.

