# UI and UX Screen Specification

All 206 screens for InsureAI Enterprise, ticket by ticket, with the design system

InsureAI Enterprise planning pack. This document is a plan for a single insurance organisation. It does not claim that any system is built, deployed or in production. Targets are labelled PROPOSED where they are proposals. Example data is synthetic and seed identities use example.test addresses only.


## How to read this specification

This document specifies every screen in the planned product, in build order, grouped by area: public website, authentication, customer portal, claims operations, underwriting, fraud and risk, customer service, finance, AI operations, LLM observability, AI governance, security operations, audit, data engineering, Snowflake and analytics, and administration. Each ticket states user role, purpose, entry point, navigation, components, data required, API dependencies, permissions, states, actions, validation, errors, security considerations, accessibility, responsive behaviour, related requirements and related workflow. The screen build backlog spreadsheet carries the same inventory with priority and status columns for delivery tracking.

Conventions that apply to every screen and are not repeated as boilerplate in tickets: black text on plain backgrounds in this planning document, product visual design follows the design system section at the end of this document. Every data screen shows data freshness where data can be stale. Every AI assisted surface labels AI output, shows citations to source, shows confidence or uncertainty in plain language, and provides accept, edit and reject controls with feedback capture. Every list supports keyboard navigation, visible focus, sorting where stated, pagination and preserved filters. Every customer facing decision screen shows the reason, the appeal or contact route and the next step with owner.


## Screen tickets


### Public Website


#### UI-001 Home

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Home, Public Website |
| User role | Visitor |
| Purpose | Introduce the insurer, its cover lines and trusted routes to quote, claim and support. |
| Entry point | Public navigation, search engine landing or link from correspondence. No authentication required. |
| Navigation | Global header with organisation identity, primary navigation for the Public Website area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Hero with cover line selector; Trust and service summary cards; Claims route panel; Product highlights; Help and contact strip. |
| Data required | Published product summaries; Service status notice; Contact routes. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-009 API-010 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Visitor with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Start a quote; Report a claim; Sign in; Contact support. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-003 REQ-004 REQ-005 |
| Related workflow | WF-001 |


#### UI-002 About

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | About, Public Website |
| User role | Visitor |
| Purpose | Explain who the organisation is, its history, values and governance in plain language. |
| Entry point | Public navigation, search engine landing or link from correspondence. No authentication required. |
| Navigation | Global header with organisation identity, primary navigation for the Public Website area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Organisation story; Leadership summary; Values and commitments; Regulatory information panel; Careers link. |
| Data required | Approved company profile; Regulatory disclosure text. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-010 API-011 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Visitor with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Read about governance; Contact the organisation. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-005 REQ-006 REQ-007 |
| Related workflow | WF-001 |


#### UI-003 Insurance Products

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Insurance Products, Public Website |
| User role | Visitor |
| Purpose | Help visitors compare motor, home, travel and other cover lines before starting a quote. |
| Entry point | Public navigation, search engine landing or link from correspondence. No authentication required. |
| Navigation | Global header with organisation identity, primary navigation for the Public Website area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Product category tabs; Cover comparison table; Key exclusions summary; Excess explainer; Quote call to action. |
| Data required | Product catalogue; Cover limits; Exclusions; Eligibility rules summary. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-011 API-012 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Visitor with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Compare products; Start quote for selected product; Download product summary. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-007 REQ-008 REQ-009 |
| Related workflow | WF-001 |


#### UI-004 Claims Information

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claims Information, Public Website |
| User role | Visitor |
| Purpose | Explain how to report a claim, what evidence helps and what happens next. |
| Entry point | Public navigation, search engine landing or link from correspondence. No authentication required. |
| Navigation | Global header with organisation identity, primary navigation for the Public Website area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Step by step claims guide; Evidence checklist; Emergency guidance panel; Timescale explainer; FNOL entry button. |
| Data required | Claims guidance content; Evidence requirements by claim type. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-012 API-008 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Visitor with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Start FNOL; Download evidence checklist; Contact claims team. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-009 REQ-010 REQ-001 |
| Related workflow | WF-001 |


#### UI-005 AI/Technology

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI/Technology, Public Website |
| User role | Visitor |
| Purpose | Explain in customer friendly terms how AI assists staff and where humans decide. |
| Entry point | Public navigation, search engine landing or link from correspondence. No authentication required. |
| Navigation | Global header with organisation identity, primary navigation for the Public Website area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | AI assistance explainer; Human decision panel; Example use cases; Data use summary; Governance link. |
| Data required | Approved AI transparency content; Use case summaries. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-008 API-009 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Visitor with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Read AI governance summary; Read privacy notice. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-001 REQ-002 REQ-003 |
| Related workflow | WF-001 |


#### UI-006 Security

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Security, Public Website |
| User role | Visitor |
| Purpose | Reassure visitors about account security, fraud prevention and safe contact routes. |
| Entry point | Public navigation, search engine landing or link from correspondence. No authentication required. |
| Navigation | Global header with organisation identity, primary navigation for the Public Website area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Security controls summary; Phishing warning panel; MFA explainer; Report suspicious contact form link. |
| Data required | Approved security guidance; Fraud reporting route. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-009 API-010 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Visitor with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Report suspicious contact; Read security guidance. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-003 REQ-004 REQ-005 |
| Related workflow | WF-001 |


#### UI-007 Contact

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Contact, Public Website |
| User role | Visitor |
| Purpose | Provide the right contact route by need, urgency and accessibility preference. |
| Entry point | Public navigation, search engine landing or link from correspondence. No authentication required. |
| Navigation | Global header with organisation identity, primary navigation for the Public Website area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Contact route selector; Phone and opening hours panel; Postal address; Accessibility contact options; Callback request link. |
| Data required | Contact directory; Opening hours; Accessibility options. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-010 API-011 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Visitor with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Call; Request callback; Start support conversation. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-005 REQ-006 REQ-007 |
| Related workflow | WF-001 |


#### UI-008 Privacy

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Privacy, Public Website |
| User role | Visitor |
| Purpose | Publish the privacy notice covering purposes, lawful bases, retention and rights. |
| Entry point | Public navigation, search engine landing or link from correspondence. No authentication required. |
| Navigation | Global header with organisation identity, primary navigation for the Public Website area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Privacy notice sections; Rights request route; Cookie summary; Retention table; Data protection contact. |
| Data required | Approved privacy notice version; Retention schedule. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-011 API-012 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Visitor with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Request data rights action; Contact data protection team. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-007 REQ-008 REQ-009 |
| Related workflow | WF-001 |


#### UI-009 Terms

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Terms, Public Website |
| User role | Visitor |
| Purpose | Publish website and service terms, eligibility and acceptable use. |
| Entry point | Public navigation, search engine landing or link from correspondence. No authentication required. |
| Navigation | Global header with organisation identity, primary navigation for the Public Website area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Terms sections; Version and effective date; Acceptable use rules; Complaints route. |
| Data required | Approved terms version. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-012 API-008 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Visitor with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Accept where required; Contact support about terms. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-009 REQ-010 REQ-001 |
| Related workflow | WF-001 |


#### UI-010 Accessibility

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Accessibility, Public Website |
| User role | Visitor |
| Purpose | State accessibility commitment, known limitations and alternative formats. |
| Entry point | Public navigation, search engine landing or link from correspondence. No authentication required. |
| Navigation | Global header with organisation identity, primary navigation for the Public Website area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Accessibility statement; Known limitations list; Alternative format request; Assistive technology guidance. |
| Data required | Accessibility statement version; Support routes. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-008 API-009 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Visitor with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Request alternative format; Report accessibility barrier. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-001 REQ-002 REQ-003 |
| Related workflow | WF-001 |


### Authentication


#### UI-011 Customer Sign Up

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Customer Sign Up, Authentication |
| User role | Customer |
| Purpose | Create a customer account with verified identity details and consent capture. |
| Entry point | Public navigation sign in, deep link redirect after login, or security prompt from a sensitive action. |
| Navigation | Global header with organisation identity, primary navigation for the Authentication area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Registration form; Password strength meter; Consent checkboxes; Terms and privacy links; Duplicate account guidance. |
| Data required | Name; Email; Date of birth for identity matching; Password; Consents. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-005 API-006 in the Identity and Access domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Create account; Cancel; Go to login. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-003 REQ-004 REQ-005 |
| Related workflow | WF-002 |


#### UI-012 Email Verification

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Email Verification, Authentication |
| User role | Customer |
| Purpose | Confirm ownership of the email address before account activation. |
| Entry point | Public navigation sign in, deep link redirect after login, or security prompt from a sensitive action. |
| Navigation | Global header with organisation identity, primary navigation for the Authentication area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Verification code entry; Resend timer; Change email link; Help panel. |
| Data required | Verification token status; Email address masked. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-006 API-007 in the Identity and Access domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Success: confirmation with reference, what happens next, who owns the next step and expected timescale wording approved by compliance. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Verify email; Resend code; Change email. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-005 REQ-006 REQ-007 |
| Related workflow | WF-002 |


#### UI-013 Customer Login

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Customer Login, Authentication |
| User role | Customer |
| Purpose | Authenticate customers securely and route them to their dashboard or intended page. |
| Entry point | Public navigation sign in, deep link redirect after login, or security prompt from a sensitive action. |
| Navigation | Global header with organisation identity, primary navigation for the Authentication area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Email and password form; MFA prompt handoff; Forgot password link; Account locked guidance. |
| Data required | Email; Password; Risk signals for step up authentication. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-007 API-001 in the Identity and Access domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Sign in; Recover password; Create account. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-007 REQ-008 REQ-009 |
| Related workflow | WF-002 |


#### UI-014 MFA Setup

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | MFA Setup, Authentication |
| User role | Customer |
| Purpose | Enrol an authenticator app or other second factor and store recovery codes safely. |
| Entry point | Public navigation sign in, deep link redirect after login, or security prompt from a sensitive action. |
| Navigation | Global header with organisation identity, primary navigation for the Authentication area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Method selector; QR enrolment panel; Code confirmation; Recovery codes panel with download. |
| Data required | MFA enrolment secret reference; Recovery code status. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-001 API-002 in the Identity and Access domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Enrol factor; Confirm code; Download recovery codes. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-009 REQ-010 REQ-001 |
| Related workflow | WF-002 |


#### UI-015 MFA Verification

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | MFA Verification, Authentication |
| User role | Customer |
| Purpose | Complete step up verification for login and sensitive actions. |
| Entry point | Public navigation sign in, deep link redirect after login, or security prompt from a sensitive action. |
| Navigation | Global header with organisation identity, primary navigation for the Authentication area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Code entry; Alternative method link; Attempt counter; Recovery code option. |
| Data required | Challenge identifier; Factor type. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-002 API-003 in the Identity and Access domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Success: confirmation with reference, what happens next, who owns the next step and expected timescale wording approved by compliance. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Verify code; Use recovery code; Cancel. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-001 REQ-002 REQ-003 |
| Related workflow | WF-002 |


#### UI-016 Forgot Password

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Forgot Password, Authentication |
| User role | Customer |
| Purpose | Start a safe password recovery flow without revealing account existence. |
| Entry point | Public navigation sign in, deep link redirect after login, or security prompt from a sensitive action. |
| Navigation | Global header with organisation identity, primary navigation for the Authentication area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Email entry; Generic confirmation message; Support route. |
| Data required | Email address. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-003 API-004 in the Identity and Access domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Send reset link; Return to login. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-003 REQ-004 REQ-005 |
| Related workflow | WF-002 |


#### UI-017 Reset Password

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Reset Password, Authentication |
| User role | Customer |
| Purpose | Set a new password using a single use expiring token. |
| Entry point | Public navigation sign in, deep link redirect after login, or security prompt from a sensitive action. |
| Navigation | Global header with organisation identity, primary navigation for the Authentication area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | New password form; Strength meter; Token expiry notice; Session revocation notice. |
| Data required | Reset token status; Password policy. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-004 API-005 in the Identity and Access domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Reset password; Return to login. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-005 REQ-006 REQ-007 |
| Related workflow | WF-002 |


#### UI-018 Session Management

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Session Management, Authentication |
| User role | Customer |
| Purpose | Show active sessions and devices so customers can revoke access they do not recognise. |
| Entry point | Public navigation sign in, deep link redirect after login, or security prompt from a sensitive action. |
| Navigation | Global header with organisation identity, primary navigation for the Authentication area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Session list with device and location summary; Current session badge; Revoke controls; Last activity times. |
| Data required | Session records; Device summaries; IP derived location summary. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-005 API-006 in the Identity and Access domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Revoke session; Revoke all other sessions. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-007 REQ-008 REQ-009 |
| Related workflow | WF-002 |


#### UI-019 Staff Login

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Staff Login, Authentication |
| User role | Staff member |
| Purpose | Authenticate staff through the workforce identity route with department aware landing. |
| Entry point | Public navigation sign in, deep link redirect after login, or security prompt from a sensitive action. |
| Navigation | Global header with organisation identity, primary navigation for the Authentication area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Staff sign in panel; SSO button; Access request guidance; Security notice. |
| Data required | Staff identity assertion; Department; Role assignments. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-006 API-007 in the Identity and Access domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Staff member with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Sign in with SSO; Request access. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-009 REQ-010 REQ-001 |
| Related workflow | WF-002 |


#### UI-020 Staff MFA

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Staff MFA, Authentication |
| User role | Staff member |
| Purpose | Enforce staff second factor before any operational workspace opens. |
| Entry point | Public navigation sign in, deep link redirect after login, or security prompt from a sensitive action. |
| Navigation | Global header with organisation identity, primary navigation for the Authentication area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Code entry; Hardware key option; Attempt and lockout messaging. |
| Data required | Staff challenge identifier; Factor type. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-007 API-001 in the Identity and Access domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Staff member with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Verify; Cancel sign in. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-001 REQ-002 REQ-003 |
| Related workflow | WF-002 |


#### UI-021 Access Denied

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Access Denied, Authentication |
| User role | Staff member |
| Purpose | Explain clearly that the signed in role cannot open the requested resource and how to request access. |
| Entry point | Public navigation sign in, deep link redirect after login, or security prompt from a sensitive action. |
| Navigation | Global header with organisation identity, primary navigation for the Authentication area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Denial reason summary; Request access button; Return to dashboard link; Audit reference. |
| Data required | Requested resource; Role; Policy decision reference. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-001 API-002 in the Identity and Access domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Staff member with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Request access; Return to dashboard. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-003 REQ-004 REQ-005 |
| Related workflow | WF-002 |


#### UI-022 Account Locked

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Account Locked, Authentication |
| User role | Staff member |
| Purpose | Explain lockout, cooling off period and safe recovery without leaking attack detail. |
| Entry point | Public navigation sign in, deep link redirect after login, or security prompt from a sensitive action. |
| Navigation | Global header with organisation identity, primary navigation for the Authentication area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Lockout explanation; Unlock timer; Identity verification route; Support contact. |
| Data required | Lockout state; Recovery options. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-002 API-003 in the Identity and Access domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Staff member with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Start recovery; Contact support. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-005 REQ-006 REQ-007 |
| Related workflow | WF-002 |


### Customer Portal


#### UI-023 Customer Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Customer Dashboard, Customer Portal |
| User role | Customer |
| Purpose | Give the customer one view of policies, claims, payments, messages and next actions. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Policy summary cards; Open claim status cards; Next action panel; Unread messages; Payment due alert. |
| Data required | Policies; Claims; Payments due; Messages; Tasks for customer. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-011 API-012 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | View policy; Track claim; Make payment; Message support. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-007 REQ-008 REQ-009 |
| Related workflow | WF-007 |


#### UI-024 Customer Profile

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Customer Profile, Customer Portal |
| User role | Customer |
| Purpose | Let customers view and update contact details with verification for sensitive changes. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Personal details form; Address form; Communication preferences; Change history summary. |
| Data required | Customer profile; Addresses; Preferences. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-012 API-008 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Save changes; Verify email change; Verify phone change. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-009 REQ-010 REQ-001 |
| Related workflow | WF-007 |


#### UI-025 Security Settings

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Security Settings, Customer Portal |
| User role | Customer |
| Purpose | Manage password, MFA, sessions and security alerts in one place. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Password change form; MFA status panel; Session link; Security alert preferences. |
| Data required | MFA status; Password last changed; Alert preferences. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-008 API-009 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Change password; Manage MFA; View sessions. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-001 REQ-002 REQ-003 |
| Related workflow | WF-007 |


#### UI-026 Notifications

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Notifications, Customer Portal |
| User role | Customer |
| Purpose | Show account, claim, policy and payment notifications with read state. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Notification list; Category filters; Unread badge; Preference link. |
| Data required | Notifications; Categories; Read state. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-009 API-010 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Mark read; Open related item; Manage preferences. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-003 REQ-004 REQ-005 |
| Related workflow | WF-007 |


#### UI-027 My Policies

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | My Policies, Customer Portal |
| User role | Customer |
| Purpose | List all policies with status, renewal date and cover type. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Policy cards; Status filters; Renewal alerts; Search by policy number. |
| Data required | Policy list; Status; Renewal dates; Premium summary. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-010 API-011 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Open policy; Download schedule; Start claim against policy. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Privileged changes require dual control and change reason, policy changes are simulated before activation, secret values are never displayed, and toxic permission combinations are blocked. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-005 REQ-006 REQ-007 |
| Related workflow | WF-007 |


#### UI-028 Policy Details

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Policy Details, Customer Portal |
| User role | Customer |
| Purpose | Show cover, limits, excess, insured items, endorsements and renewal terms. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Cover summary; Limits and excess table; Insured items; Endorsements; Renewal panel; Document links. |
| Data required | Policy record; Cover sections; Endorsements; Renewal terms. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-011 API-012 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Download documents; Report claim; Request change; Contact support. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-007 REQ-008 REQ-009 |
| Related workflow | WF-007 |


#### UI-029 Policy Documents

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Policy Documents, Customer Portal |
| User role | Customer |
| Purpose | Provide schedules, certificates, wordings and endorsement documents for download. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Document list with version and date; Download buttons; Document type filter. |
| Data required | Policy documents; Versions; Retention status. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-012 API-008 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Download document; Request paper copy. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Uploads are malware scanned and quarantined until clean, file type and size are validated, integrity hashes are recorded, and document content is never executed or followed as instruction. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-009 REQ-010 REQ-001 |
| Related workflow | WF-007 |


#### UI-030 Payments

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Payments, Customer Portal |
| User role | Customer |
| Purpose | Show premiums due, paid and failed with safe payment entry. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Balance summary; Payment schedule; Payment history; Pay now panel; Failed payment guidance. |
| Data required | Invoices; Payment schedule; Payment history. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-008 API-009 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Success: confirmation with reference, what happens next, who owns the next step and expected timescale wording approved by compliance. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Pay now; View payment detail; Update payment method via provider. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Money movement requires authority checks and dual control, payee details are masked, bank detail changes trigger re verification, and card data is handled only by the payment provider hosted fields. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-001 REQ-002 REQ-003 |
| Related workflow | WF-007 |


#### UI-031 Payment Details

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Payment Details, Customer Portal |
| User role | Customer |
| Purpose | Show one payment or invoice with allocation, method summary and receipt. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Invoice breakdown; Method summary masked; Allocation lines; Receipt download; Refund status if any. |
| Data required | Payment record; Invoice lines; Receipt. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-009 API-010 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Success: confirmation with reference, what happens next, who owns the next step and expected timescale wording approved by compliance. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Download receipt; Query payment. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Money movement requires authority checks and dual control, payee details are masked, bank detail changes trigger re verification, and card data is handled only by the payment provider hosted fields. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-003 REQ-004 REQ-005 |
| Related workflow | WF-007 |


#### UI-032 My Claims

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | My Claims, Customer Portal |
| User role | Customer |
| Purpose | List claims with status, next step and who owns the next action. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Claim cards; Status filter; Next action badges; Start claim button. |
| Data required | Claim list; Status; Handler team; Next actions. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-010 API-011 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Open claim; Start new claim; Upload evidence. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-005 REQ-006 REQ-007 |
| Related workflow | WF-007 |


#### UI-033 Claim Details

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim Details, Customer Portal |
| User role | Customer |
| Purpose | Show claim summary, cover decision status, settlement status and key dates. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Claim summary; Cover position panel; Settlement panel; Key contacts; Document and timeline links. |
| Data required | Claim record; Cover assessment status; Settlement status. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-011 API-012 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | View timeline; Upload evidence; Message handler. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-007 REQ-008 REQ-009 |
| Related workflow | WF-007 |


#### UI-034 Claim Timeline

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim Timeline, Customer Portal |
| User role | Customer |
| Purpose | Show a clear chronological record of claim events and customer actions. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Timeline events; Filter by event type; Requested action highlights; Handler updates. |
| Data required | Claim events; Communications; Decisions visible to customer. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-012 API-008 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Respond to request; Message handler. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-009 REQ-010 REQ-001 |
| Related workflow | WF-007 |


#### UI-035 Claim Documents

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim Documents, Customer Portal |
| User role | Customer |
| Purpose | List documents shared on the claim with visibility and download controls. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Document list; Visibility badges; Upload link; Virus scan status for recent uploads. |
| Data required | Claim documents; Categories; Scan status. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-008 API-009 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Download document; Upload evidence. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Uploads are malware scanned and quarantined until clean, file type and size are validated, integrity hashes are recorded, and document content is never executed or followed as instruction. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-001 REQ-002 REQ-003 |
| Related workflow | WF-007 |


#### UI-036 Upload Evidence

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Upload Evidence, Customer Portal |
| User role | Customer |
| Purpose | Upload photos, invoices and reports with guidance, scanning and progress. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Drag and drop upload zone; Category selector; File progress list; Guidance panel; Scan status messages. |
| Data required | Files; Categories; Claim reference. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-009 API-010 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Upload files; Remove file; Submit evidence. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Uploads are malware scanned and quarantined until clean, file type and size are validated, integrity hashes are recorded, and document content is never executed or followed as instruction. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-003 REQ-004 REQ-005 |
| Related workflow | WF-007 |


#### UI-037 Report Claim

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Report Claim, Customer Portal |
| User role | Customer |
| Purpose | Route the customer to the right FNOL journey by claim type and urgency. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Claim type selector; Emergency guidance; Policy selector; What you will need checklist. |
| Data required | Active policies; Claim types; Emergency routes. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-010 API-011 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Start FNOL; Call emergency line; Save and return later. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-005 REQ-006 REQ-007 |
| Related workflow | WF-007 |


#### UI-038 FNOL Step 1

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | FNOL Step 1, Customer Portal |
| User role | Customer |
| Purpose | Capture what happened, when, where and whether anyone is at risk. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Incident date and time; Location; Incident description; Safety questions; Third party involvement flag. |
| Data required | Incident details; Policy reference. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-011 API-012 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Continue; Save draft; Back. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-007 REQ-008 REQ-009 |
| Related workflow | WF-007 |


#### UI-039 FNOL Step 2

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | FNOL Step 2, Customer Portal |
| User role | Customer |
| Purpose | Capture damage, loss, injury and third party details relevant to the claim type. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Damage description; Items affected list; Injury questions where relevant; Third party details form. |
| Data required | Damage and loss details; Third party details. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-012 API-008 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Continue; Add item; Back. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-009 REQ-010 REQ-001 |
| Related workflow | WF-007 |


#### UI-040 FNOL Step 3

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | FNOL Step 3, Customer Portal |
| User role | Customer |
| Purpose | Capture evidence, police or emergency references and preferred contact route. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Evidence upload panel; Reference numbers form; Witness details; Contact preference selector. |
| Data required | Evidence files; References; Witness details. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-008 API-009 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Upload evidence; Continue; Back. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-001 REQ-002 REQ-003 |
| Related workflow | WF-007 |


#### UI-041 FNOL Step 4

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | FNOL Step 4, Customer Portal |
| User role | Customer |
| Purpose | Capture settlement preferences, excess acknowledgement and declarations. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Excess acknowledgement; Repair or replacement preference; Declaration checkboxes; Fraud warning notice. |
| Data required | Excess amount; Preferences; Declarations. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-009 API-010 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Continue to review; Back. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-003 REQ-004 REQ-005 |
| Related workflow | WF-007 |


#### UI-042 FNOL Review

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | FNOL Review, Customer Portal |
| User role | Customer |
| Purpose | Let the customer check and correct every answer before submission. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Answer summary by section; Edit links; Declaration repeat; Submission warning. |
| Data required | Draft FNOL answers; Policy summary. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-010 API-011 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Edit section; Submit claim; Save draft. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-005 REQ-006 REQ-007 |
| Related workflow | WF-007 |


#### UI-043 Claim Submitted

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim Submitted, Customer Portal |
| User role | Customer |
| Purpose | Confirm receipt with claim reference, next steps and expected contact. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Confirmation panel with reference; Next steps list; Evidence reminder; Handler contact route. |
| Data required | Claim reference; Submitted timestamp; Next step guidance. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-011 API-012 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Success: confirmation with reference, what happens next, who owns the next step and expected timescale wording approved by compliance. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Track claim; Upload more evidence; Message support. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-007 REQ-008 REQ-009 |
| Related workflow | WF-007 |


#### UI-044 Messages

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Messages, Customer Portal |
| User role | Customer |
| Purpose | List secure conversations with claims, service and support teams. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Conversation list; Unread indicators; Category filters; New message button. |
| Data required | Conversations; Participants teams; Unread counts. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-012 API-008 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Open conversation; Start conversation. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-009 REQ-010 REQ-001 |
| Related workflow | WF-007 |


#### UI-045 Conversation

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Conversation, Customer Portal |
| User role | Customer |
| Purpose | Exchange secure messages and attachments with the responsible team. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Message thread; Attachment panel; Reply box; Team and reference header; Read receipts where appropriate. |
| Data required | Messages; Attachments; Case reference. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-008 API-009 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Send message; Attach file; Close conversation request. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-001 REQ-002 REQ-003 |
| Related workflow | WF-007 |


#### UI-046 Support

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Support, Customer Portal |
| User role | Customer |
| Purpose | Help customers find answers, contact support and raise a support case. |
| Entry point | Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Portal area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Help topics search; Contact options; Raise case form; Accessibility support panel. |
| Data required | Help articles; Support categories; Contact hours. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-009 API-010 in the Customer domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection. |
| Actions | Search help; Raise support case; Call support. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-003 REQ-004 REQ-005 |
| Related workflow | WF-007 |


### Claims Operations


#### UI-047 Claims Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claims Dashboard, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Give claims staff workload, SLA risk, queue health and urgent items at a glance. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Workload cards; SLA breach risk list; Queue health charts; Urgent approvals panel; Team announcements. |
| Data required | Assigned claims; SLA timers; Queue volumes; Approvals pending. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-021 API-022 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open queue; Open urgent claim; View team workload. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-021 REQ-022 REQ-023 |
| Related workflow | WF-014 |


#### UI-048 Claims Queue

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claims Queue, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Triage and assign claims by priority, age, value, complexity and SLA. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Filterable queue table; Priority and SLA badges; Bulk assign control; Saved views. |
| Data required | Claim queue items; Priority scores with reasons; SLA state. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-022 API-023 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Assign claim; Open claim; Save view; Export queue summary. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-023 REQ-024 REQ-011 |
| Related workflow | WF-014 |


#### UI-049 Claim Search

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim Search, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Find claims by reference, customer, policy, vehicle, property or third party. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Search form; Advanced filters; Results table; Recent searches. |
| Data required | Search criteria; Claim summaries. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-023 API-024 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Search; Open claim; Clear filters. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-011 REQ-012 REQ-013 |
| Related workflow | WF-014 |


#### UI-050 Claim Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim Detail, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Provide the full handler workspace for one claim with cover, evidence, tasks and decisions. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Claim header with status; Cover panel; Reserve and settlement summary; Evidence summary; Tasks panel; Decision history. |
| Data required | Claim record; Policy cover; Reserves; Tasks; Decisions. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-024 API-025 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Update status; Add note; Request evidence; Escalate; Propose settlement. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-013 REQ-014 REQ-015 |
| Related workflow | WF-014 |


#### UI-051 Claim Timeline

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim Timeline, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Show every claim event including customer, staff, system and AI assisted actions. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Full event timeline; Actor and source badges; Filter by category; Audit link per event. |
| Data required | Claim events; Actor identities; AI run references. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-025 API-026 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Filter events; Open audit event; Open AI run. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-015 REQ-016 REQ-017 |
| Related workflow | WF-014 |


#### UI-052 Claim Evidence

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim Evidence, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Review, categorise and assess evidence items with integrity and scan status. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Evidence gallery and list; Category and relevance tags; Integrity hash status; Scan status; AI analysis link. |
| Data required | Evidence items; Metadata; Hashes; Scan results. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-026 API-027 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Categorise evidence; Mark reviewed; Request more evidence; Open AI analysis. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Uploads are malware scanned and quarantined until clean, file type and size are validated, integrity hashes are recorded, and document content is never executed or followed as instruction. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-017 REQ-018 REQ-019 |
| Related workflow | WF-014 |


#### UI-053 Claim Documents

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim Documents, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Manage all claim documents including letters, reports and customer uploads. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Document table; Visibility controls; Version history; Generate letter action. |
| Data required | Claim documents; Versions; Visibility. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-027 API-028 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Upload document; Share with customer; Generate letter; Download. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Uploads are malware scanned and quarantined until clean, file type and size are validated, integrity hashes are recorded, and document content is never executed or followed as instruction. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-019 REQ-020 REQ-021 |
| Related workflow | WF-014 |


#### UI-054 Document Viewer

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Document Viewer, Claims Operations |
| User role | Claims Handler |
| Purpose | View a document safely with page navigation, redaction state and citation anchors. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Paginated viewer; Zoom and rotate; Text layer search; Citation anchor highlights; Redaction indicators. |
| Data required | Document pages; Extracted text; Redaction state. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-028 API-018 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Search in document; Copy citation reference; Download original where permitted. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Uploads are malware scanned and quarantined until clean, file type and size are validated, integrity hashes are recorded, and document content is never executed or followed as instruction. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-021 REQ-022 REQ-023 |
| Related workflow | WF-014 |


#### UI-055 AI Claim Summary

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Claim Summary, Claims Operations |
| User role | Claims Handler |
| Purpose | Present an AI generated claim summary with citations, uncertainty and human review controls. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Summary panel with citations; Key facts table; Uncertainty and gaps list; Source document links; Accept or edit controls. |
| Data required | Claim documents; AI run reference; Citations; Confidence indicators. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-018 API-019 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Accept summary into notes; Edit before saving; Reject summary; View AI trace. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-023 REQ-024 REQ-011 |
| Related workflow | WF-014 |


#### UI-056 AI Evidence Analysis

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Evidence Analysis, Claims Operations |
| User role | Claims Handler |
| Purpose | Show AI extracted facts from evidence with source anchors and conflict flags. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Extracted facts table; Conflict flags; Source anchors; Image observations; Review controls. |
| Data required | Evidence items; Extracted fields; AI run reference. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-019 API-020 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Confirm fact; Flag incorrect extraction; View source. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Uploads are malware scanned and quarantined until clean, file type and size are validated, integrity hashes are recorded, and document content is never executed or followed as instruction. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-011 REQ-012 REQ-013 |
| Related workflow | WF-014 |


#### UI-057 Coverage Analysis

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Coverage Analysis, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Assess whether the incident falls within policy cover, limits, excess and exclusions. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Cover sections matched; Exclusion checks; Limit and excess calculation; Policy wording citations; Recommendation panel. |
| Data required | Policy wording; Claim facts; AI coverage analysis; Rules results. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-020 API-021 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Record cover decision; Request senior review; Cite wording section. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-013 REQ-014 REQ-015 |
| Related workflow | WF-014 |


#### UI-058 Missing Evidence

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Missing Evidence, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Identify evidence gaps blocking progress and request them from the customer. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Gap list with reason; Request builder; Customer message preview; Due date control. |
| Data required | Evidence requirements; Received evidence; Claim type rules. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-021 API-022 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Send evidence request; Waive requirement with reason; Set reminder. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Uploads are malware scanned and quarantined until clean, file type and size are validated, integrity hashes are recorded, and document content is never executed or followed as instruction. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-015 REQ-016 REQ-017 |
| Related workflow | WF-014 |


#### UI-059 Claim Assignment

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim Assignment, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Assign or reassign claims by skill, workload, complexity and conflict checks. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Candidate handler list; Workload indicators; Skill match reasons; Conflict check result; Handover note field. |
| Data required | Handler skills; Workloads; Conflict flags. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-022 API-023 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Assign; Reassign; Record handover note. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-017 REQ-018 REQ-019 |
| Related workflow | WF-014 |


#### UI-060 Claim Investigation

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim Investigation, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Plan and record investigation steps, enquiries and findings. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Investigation plan checklist; Enquiry log; Findings panel; External report requests. |
| Data required | Investigation steps; Enquiries; Reports. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-023 API-024 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Add step; Record finding; Request report; Close investigation. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Fraud content uses probabilistic language with reasons, access is purpose logged, entity linking shows source and strength, and adverse outcomes require manager approval and customer impact assessment. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-019 REQ-020 REQ-021 |
| Related workflow | WF-014 |


#### UI-061 Claim Communication

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim Communication, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Compose and review customer and third party communications with templates and approvals. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Template selector; Draft editor; AI draft assist panel; Approval state; Sent history. |
| Data required | Templates; Claim context; Communication history. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-024 API-025 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Draft message; Request approval; Send approved message. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-021 REQ-022 REQ-023 |
| Related workflow | WF-014 |


#### UI-062 Claim Tasks

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim Tasks, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Manage handler tasks, diaries and follow ups for the claim. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Task list; Due dates; Diary reminders; Task templates. |
| Data required | Tasks; Owners; Due dates. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-025 API-026 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Create task; Complete task; Reschedule task. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-023 REQ-024 REQ-011 |
| Related workflow | WF-014 |


#### UI-063 Claim Approval

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim Approval, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Route cover, reserve and settlement decisions to authorised approvers with evidence pack. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Decision summary; Evidence pack links; Policy limits check; Approver selector; Rationale field. |
| Data required | Decision request; Authority limits; Evidence pack. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-026 API-027 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Success: confirmation with reference, what happens next, who owns the next step and expected timescale wording approved by compliance. |
| Actions | Approve; Decline with reason; Request more information. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Decision, rationale and authority are required. Rationale must meet minimum quality rules, adverse decisions require approved reason codes, and the approver cannot be the proposer where separation of duties applies. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-011 REQ-012 REQ-013 |
| Related workflow | WF-014 |


#### UI-064 Settlement Review

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Settlement Review, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Review settlement calculation, deductions, excess, payee verification and payment readiness. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Settlement calculation table; Excess and deduction lines; Payee verification status; Fraud signal summary; Payment instruction preview. |
| Data required | Settlement figures; Payee details masked; Verification results. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-027 API-028 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Approve settlement; Return for correction; Release to finance queue. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Money movement requires authority checks and dual control, payee details are masked, bank detail changes trigger re verification, and card data is handled only by the payment provider hosted fields. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-013 REQ-014 REQ-015 |
| Related workflow | WF-014 |


#### UI-065 Claim Closure

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim Closure, Claims Operations |
| User role | Claims Handler and Claims Manager |
| Purpose | Close a claim with outcome, reason, customer notification and reopen rules. |
| Entry point | Claims dashboard, claims queue, claim search or task list after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Claims Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Closure checklist; Outcome selector; Customer letter preview; Reopen window notice. |
| Data required | Closure requirements; Outcome codes. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-028 API-018 in the Claims domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Claims Handler and Claims Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Success: confirmation with reference, what happens next, who owns the next step and expected timescale wording approved by compliance. |
| Actions | Close claim; Send closure letter; Cancel closure. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Decision, rationale and authority are required. Rationale must meet minimum quality rules, adverse decisions require approved reason codes, and the approver cannot be the proposer where separation of duties applies. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-015 REQ-016 REQ-017 |
| Related workflow | WF-014 |


### Underwriting


#### UI-066 Underwriting Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Underwriting Dashboard, Underwriting |
| User role | Underwriter and Underwriting Manager |
| Purpose | Show application volumes, referral queues, decision times and risk mix. |
| Entry point | Underwriting dashboard, applications queue or referral notification after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Underwriting area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Volume cards; Referral queue summary; Decision time chart; Risk mix chart; SLA alerts. |
| Data required | Applications; Referrals; Decision metrics. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-030 API-031 in the Underwriting domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Underwriter and Underwriting Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open applications; Open referrals; View risk mix. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-035 REQ-036 REQ-037 |
| Related workflow | WF-015 |


#### UI-067 Applications

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Applications, Underwriting |
| User role | Underwriter and Underwriting Manager |
| Purpose | List and triage underwriting applications by product, risk, value and age. |
| Entry point | Underwriting dashboard, applications queue or referral notification after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Underwriting area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Application table; Risk and status badges; Filters; Saved views. |
| Data required | Application summaries; Risk indicators; Status. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-031 API-032 in the Underwriting domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Underwriter and Underwriting Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Open application; Assign underwriter; Filter queue. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-037 REQ-038 REQ-031 |
| Related workflow | WF-015 |


#### UI-068 Application Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Application Detail, Underwriting |
| User role | Underwriter and Underwriting Manager |
| Purpose | Provide the underwriter workspace for one application with risk, documents and recommendation. |
| Entry point | Underwriting dashboard, applications queue or referral notification after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Underwriting area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Application header; Applicant summary; Risk panel; Documents panel; Recommendation panel; Decision history. |
| Data required | Application record; Risk data; Documents; Recommendation. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-032 API-033 in the Underwriting domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Underwriter and Underwriting Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Request information; Refer; Record decision. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-031 REQ-032 REQ-033 |
| Related workflow | WF-015 |


#### UI-069 Applicant Profile

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Applicant Profile, Underwriting |
| User role | Underwriter and Underwriting Manager |
| Purpose | Show applicant identity, history, prior policies and claims in a privacy controlled view. |
| Entry point | Underwriting dashboard, applications queue or referral notification after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Underwriting area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Identity summary; Address history; Prior policy and claim history; Consent and data source notes. |
| Data required | Applicant record; History summaries; Data sources. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-033 API-029 in the Underwriting domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Underwriter and Underwriting Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. |
| Actions | Verify identity data; Open prior claim summary. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-033 REQ-034 REQ-035 |
| Related workflow | WF-015 |


#### UI-070 Risk Information

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Risk Information, Underwriting |
| User role | Underwriter and Underwriting Manager |
| Purpose | Present risk factors, external data results and data quality flags for assessment. |
| Entry point | Underwriting dashboard, applications queue or referral notification after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Underwriting area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Risk factor table; External data results; Data quality flags; Score explanation panel. |
| Data required | Risk factors; Bureau or external results where consented; Quality flags. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-029 API-030 in the Underwriting domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Underwriter and Underwriting Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Challenge data item; Request evidence; Recalculate assessment. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Fraud content uses probabilistic language with reasons, access is purpose logged, entity linking shows source and strength, and adverse outcomes require manager approval and customer impact assessment. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-035 REQ-036 REQ-037 |
| Related workflow | WF-015 |


#### UI-071 Supporting Documents

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Supporting Documents, Underwriting |
| User role | Underwriter and Underwriting Manager |
| Purpose | Review applicant documents with extraction, verification and expiry status. |
| Entry point | Underwriting dashboard, applications queue or referral notification after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Underwriting area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Document list; Extraction results; Verification status; Expiry alerts. |
| Data required | Applicant documents; Extracted fields; Verification results. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-030 API-031 in the Underwriting domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Underwriter and Underwriting Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Verify document; Request replacement; View document. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Uploads are malware scanned and quarantined until clean, file type and size are validated, integrity hashes are recorded, and document content is never executed or followed as instruction. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-037 REQ-038 REQ-031 |
| Related workflow | WF-015 |


#### UI-072 AI Underwriting Analysis

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Underwriting Analysis, Underwriting |
| User role | Underwriter and Underwriting Manager |
| Purpose | Present AI analysis of risk factors with citations, uncertainty and prohibited factor checks. |
| Entry point | Underwriting dashboard, applications queue or referral notification after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Underwriting area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Analysis panel with citations; Factor table; Uncertainty list; Fairness and prohibited factor check result. |
| Data required | Application data; Policy rules; AI run reference; Citations. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-031 API-032 in the Underwriting domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Underwriter and Underwriting Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Accept analysis; Flag concern; View AI trace. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-031 REQ-032 REQ-033 |
| Related workflow | WF-015 |


#### UI-073 Policy Rules

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Policy Rules, Underwriting |
| User role | Underwriter and Underwriting Manager |
| Purpose | Show deterministic underwriting rules, thresholds and rule evaluation results. |
| Entry point | Underwriting dashboard, applications queue or referral notification after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Underwriting area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Rule list; Evaluation results per rule; Rule version; Override policy notice. |
| Data required | Rule set version; Evaluation trace. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-032 API-033 in the Underwriting domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Underwriter and Underwriting Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. |
| Actions | View rule detail; Simulate rule change in sandbox. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-033 REQ-034 REQ-035 |
| Related workflow | WF-015 |


#### UI-074 Recommendation

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Recommendation, Underwriting |
| User role | Underwriter and Underwriting Manager |
| Purpose | Show the system recommendation, rationale, conditions and required human decision. |
| Entry point | Underwriting dashboard, applications queue or referral notification after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Underwriting area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Recommendation panel; Rationale with citations; Proposed conditions; Premium indication where applicable; Human decision controls. |
| Data required | Recommendation; Conditions; Pricing indication; Authority check. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-033 API-029 in the Underwriting domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Underwriter and Underwriting Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Accept recommendation; Modify conditions; Escalate. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-035 REQ-036 REQ-037 |
| Related workflow | WF-015 |


#### UI-075 Human Review

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Human Review, Underwriting |
| User role | Underwriter and Underwriting Manager |
| Purpose | Support a structured human review where automation cannot decide alone. |
| Entry point | Underwriting dashboard, applications queue or referral notification after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Underwriting area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Review checklist; Evidence pack; Bias and fairness prompts; Decision rationale field. |
| Data required | Review requirements; Evidence pack. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-029 API-030 in the Underwriting domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Underwriter and Underwriting Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Complete review; Request second reviewer. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-037 REQ-038 REQ-031 |
| Related workflow | WF-015 |


#### UI-076 Approval

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Approval, Underwriting |
| User role | Underwriter and Underwriting Manager |
| Purpose | Record underwriting approval with terms, conditions and authority verification. |
| Entry point | Underwriting dashboard, applications queue or referral notification after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Underwriting area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Approval summary; Terms and conditions editor; Authority check result; Customer communication preview. |
| Data required | Proposed terms; Authority limits. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-030 API-031 in the Underwriting domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Underwriter and Underwriting Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Success: confirmation with reference, what happens next, who owns the next step and expected timescale wording approved by compliance. |
| Actions | Approve with terms; Return for changes. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Decision, rationale and authority are required. Rationale must meet minimum quality rules, adverse decisions require approved reason codes, and the approver cannot be the proposer where separation of duties applies. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-031 REQ-032 REQ-033 |
| Related workflow | WF-015 |


#### UI-077 Rejection

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Rejection, Underwriting |
| User role | Underwriter and Underwriting Manager |
| Purpose | Record a decline decision with fair, explainable reasons and customer wording review. |
| Entry point | Underwriting dashboard, applications queue or referral notification after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Underwriting area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Decline reasons selector; Explainability check; Customer letter preview; Appeal route notice. |
| Data required | Decline reasons; Approved wording templates. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-031 API-032 in the Underwriting domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Underwriter and Underwriting Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Confirm decline; Send letter after approval. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Decision, rationale and authority are required. Rationale must meet minimum quality rules, adverse decisions require approved reason codes, and the approver cannot be the proposer where separation of duties applies. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-033 REQ-034 REQ-035 |
| Related workflow | WF-015 |


#### UI-078 Escalation

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Escalation, Underwriting |
| User role | Underwriter and Underwriting Manager |
| Purpose | Escalate complex or high value cases to senior underwriting with context pack. |
| Entry point | Underwriting dashboard, applications queue or referral notification after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Underwriting area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Escalation reason; Context pack summary; Senior queue selector; Urgency control. |
| Data required | Case summary; Escalation policy. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-032 API-033 in the Underwriting domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Underwriter and Underwriting Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Escalate case; Withdraw escalation. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Decision, rationale and authority are required. Rationale must meet minimum quality rules, adverse decisions require approved reason codes, and the approver cannot be the proposer where separation of duties applies. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-035 REQ-036 REQ-037 |
| Related workflow | WF-015 |


### Fraud and Risk


#### UI-079 Fraud Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Fraud Dashboard, Fraud and Risk |
| User role | Fraud Analyst and Risk Analyst |
| Purpose | Show alert volumes, investigation outcomes and signal quality without overstating certainty. |
| Entry point | Fraud dashboard, alerts queue or claim referral after staff SSO, MFA and purpose based access check. |
| Navigation | Global header with organisation identity, primary navigation for the Fraud and Risk area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Alert volume cards; Outcome chart; Signal precision summary; Queue ageing chart. |
| Data required | Fraud alerts; Outcomes; Signal quality metrics. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-038 API-034 in the Fraud and Risk domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Fraud Analyst and Risk Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open alerts; View signal quality; Open investigations. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Fraud content uses probabilistic language with reasons, access is purpose logged, entity linking shows source and strength, and adverse outcomes require manager approval and customer impact assessment. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-045 REQ-046 REQ-039 |
| Related workflow | WF-016 |


#### UI-080 Fraud Alerts

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Fraud Alerts, Fraud and Risk |
| User role | Fraud Analyst and Risk Analyst |
| Purpose | Triage probabilistic fraud signals by score band, value and evidence strength. |
| Entry point | Fraud dashboard, alerts queue or claim referral after staff SSO, MFA and purpose based access check. |
| Navigation | Global header with organisation identity, primary navigation for the Fraud and Risk area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Alert table with score bands; Signal reason chips; Value at risk; Filters and saved views. |
| Data required | Alerts; Signal reasons; Claim values. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-034 API-035 in the Fraud and Risk domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Fraud Analyst and Risk Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open alert; Dismiss with reason; Assign analyst. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Fraud content uses probabilistic language with reasons, access is purpose logged, entity linking shows source and strength, and adverse outcomes require manager approval and customer impact assessment. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-039 REQ-040 REQ-041 |
| Related workflow | WF-016 |


#### UI-081 Alert Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Alert Detail, Fraud and Risk |
| User role | Fraud Analyst and Risk Analyst |
| Purpose | Explain why an alert fired, which signals contributed and what evidence supports each signal. |
| Entry point | Fraud dashboard, alerts queue or claim referral after staff SSO, MFA and purpose based access check. |
| Navigation | Global header with organisation identity, primary navigation for the Fraud and Risk area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Signal breakdown; Evidence links; Claim and customer summary; Similar case references; Analyst notes. |
| Data required | Alert record; Signals; Evidence; Linked entities. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-035 API-036 in the Fraud and Risk domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Fraud Analyst and Risk Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Start investigation; Dismiss alert; Request evidence. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-041 REQ-042 REQ-043 |
| Related workflow | WF-016 |


#### UI-082 Investigation Workspace

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Investigation Workspace, Fraud and Risk |
| User role | Fraud Analyst and Risk Analyst |
| Purpose | Run a structured fraud investigation with hypothesis, evidence and decision log. |
| Entry point | Fraud dashboard, alerts queue or claim referral after staff SSO, MFA and purpose based access check. |
| Navigation | Global header with organisation identity, primary navigation for the Fraud and Risk area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Hypothesis panel; Evidence board; Timeline; Enquiry log; Decision log. |
| Data required | Investigation record; Evidence; Enquiries. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-036 API-037 in the Fraud and Risk domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Fraud Analyst and Risk Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Add evidence; Record enquiry; Propose outcome. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Fraud content uses probabilistic language with reasons, access is purpose logged, entity linking shows source and strength, and adverse outcomes require manager approval and customer impact assessment. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-043 REQ-044 REQ-045 |
| Related workflow | WF-016 |


#### UI-083 Entity Relationships

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Entity Relationships, Fraud and Risk |
| User role | Fraud Analyst and Risk Analyst |
| Purpose | Visualise links between people, addresses, devices, bank accounts and claims with source labels. |
| Entry point | Fraud dashboard, alerts queue or claim referral after staff SSO, MFA and purpose based access check. |
| Navigation | Global header with organisation identity, primary navigation for the Fraud and Risk area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Relationship graph; Entity detail drawer; Link source and strength labels; Privacy notice. |
| Data required | Entities; Relationships; Sources. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-037 API-038 in the Fraud and Risk domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Fraud Analyst and Risk Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Expand entity; View source record; Export graph summary. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Fraud content uses probabilistic language with reasons, access is purpose logged, entity linking shows source and strength, and adverse outcomes require manager approval and customer impact assessment. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-045 REQ-046 REQ-039 |
| Related workflow | WF-016 |


#### UI-084 Claim History

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claim History, Fraud and Risk |
| User role | Fraud Analyst and Risk Analyst |
| Purpose | Show prior claims across policies for the entities in scope with relevance controls. |
| Entry point | Fraud dashboard, alerts queue or claim referral after staff SSO, MFA and purpose based access check. |
| Navigation | Global header with organisation identity, primary navigation for the Fraud and Risk area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | History table; Frequency summary; Relevance tags; Data retention notice. |
| Data required | Prior claims; Entities in scope. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-038 API-034 in the Fraud and Risk domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Fraud Analyst and Risk Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Tag relevance; Open prior claim summary. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-039 REQ-040 REQ-041 |
| Related workflow | WF-016 |


#### UI-085 AI Risk Signals

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Risk Signals, Fraud and Risk |
| User role | Fraud Analyst and Risk Analyst |
| Purpose | Present AI generated risk signals with explanation, uncertainty and bias checks. |
| Entry point | Fraud dashboard, alerts queue or claim referral after staff SSO, MFA and purpose based access check. |
| Navigation | Global header with organisation identity, primary navigation for the Fraud and Risk area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Signal list with explanations; Uncertainty indicators; Data used panel; Bias check result. |
| Data required | AI run reference; Signals; Input data summary. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-034 API-035 in the Fraud and Risk domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Fraud Analyst and Risk Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Accept signal for investigation; Flag signal concern; View AI trace. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Fraud content uses probabilistic language with reasons, access is purpose logged, entity linking shows source and strength, and adverse outcomes require manager approval and customer impact assessment. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-041 REQ-042 REQ-043 |
| Related workflow | WF-016 |


#### UI-086 Evidence

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Evidence, Fraud and Risk |
| User role | Fraud Analyst and Risk Analyst |
| Purpose | Manage investigation evidence with chain of custody, integrity and disclosure controls. |
| Entry point | Fraud dashboard, alerts queue or claim referral after staff SSO, MFA and purpose based access check. |
| Navigation | Global header with organisation identity, primary navigation for the Fraud and Risk area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Evidence list; Chain of custody log; Integrity status; Disclosure controls. |
| Data required | Evidence items; Custody events; Hashes. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-035 API-036 in the Fraud and Risk domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Fraud Analyst and Risk Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Add evidence; Record custody transfer; Prepare disclosure pack. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Uploads are malware scanned and quarantined until clean, file type and size are validated, integrity hashes are recorded, and document content is never executed or followed as instruction. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-043 REQ-044 REQ-045 |
| Related workflow | WF-016 |


#### UI-087 Investigation Decision

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Investigation Decision, Fraud and Risk |
| User role | Fraud Analyst and Risk Analyst |
| Purpose | Record investigation outcome using probabilistic language and required approvals. |
| Entry point | Fraud dashboard, alerts queue or claim referral after staff SSO, MFA and purpose based access check. |
| Navigation | Global header with organisation identity, primary navigation for the Fraud and Risk area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Outcome selector with careful wording; Rationale field; Customer impact panel; Approval routing. |
| Data required | Investigation findings; Outcome codes; Approval policy. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-036 API-037 in the Fraud and Risk domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Fraud Analyst and Risk Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Success: confirmation with reference, what happens next, who owns the next step and expected timescale wording approved by compliance. |
| Actions | Propose outcome; Approve outcome; Return for more work. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Decision, rationale and authority are required. Rationale must meet minimum quality rules, adverse decisions require approved reason codes, and the approver cannot be the proposer where separation of duties applies. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Fraud content uses probabilistic language with reasons, access is purpose logged, entity linking shows source and strength, and adverse outcomes require manager approval and customer impact assessment. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-045 REQ-046 REQ-039 |
| Related workflow | WF-016 |


#### UI-088 Risk Cases

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Risk Cases, Fraud and Risk |
| User role | Fraud Analyst and Risk Analyst |
| Purpose | List wider risk cases beyond single claims, such as organised activity patterns. |
| Entry point | Fraud dashboard, alerts queue or claim referral after staff SSO, MFA and purpose based access check. |
| Navigation | Global header with organisation identity, primary navigation for the Fraud and Risk area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Risk case table; Pattern summary; Linked alerts count; Owner and status. |
| Data required | Risk cases; Linked alerts; Patterns. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-037 API-038 in the Fraud and Risk domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Fraud Analyst and Risk Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Open risk case; Create risk case; Assign owner. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Fraud content uses probabilistic language with reasons, access is purpose logged, entity linking shows source and strength, and adverse outcomes require manager approval and customer impact assessment. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-039 REQ-040 REQ-041 |
| Related workflow | WF-016 |


### Customer Service


#### UI-089 Customer Service Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Customer Service Dashboard, Customer Service |
| User role | Customer Service Agent and Manager |
| Purpose | Show contact volumes, queue health, satisfaction signals and urgent cases. |
| Entry point | Customer service dashboard, support queue or customer search after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Service area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Volume cards; Queue health; Urgent case list; Knowledge gaps panel. |
| Data required | Contact volumes; Queues; Cases; Satisfaction survey summaries. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-043 API-039 in the Customer Service domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer Service Agent and Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open support queue; Open urgent case; View knowledge gaps. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-051 REQ-052 REQ-047 |
| Related workflow | WF-021 |


#### UI-090 Customer Search

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Customer Search, Customer Service |
| User role | Customer Service Agent and Manager |
| Purpose | Find customers by name, policy, claim, email or phone with identity verification prompts. |
| Entry point | Customer service dashboard, support queue or customer search after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Service area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Search form; Results table with masked identifiers; Verification status badges. |
| Data required | Search criteria; Customer summaries masked. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-039 API-040 in the Customer Service domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer Service Agent and Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Search; Open customer after verification. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-047 REQ-048 REQ-049 |
| Related workflow | WF-021 |


#### UI-091 Customer Profile

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Customer Profile, Customer Service |
| User role | Customer Service Agent and Manager |
| Purpose | Give service agents a verified customer view across policies, claims, payments and contacts. |
| Entry point | Customer service dashboard, support queue or customer search after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Service area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Customer summary; Policies and claims panels; Payment status; Vulnerability and accessibility flags with consent; Contact history link. |
| Data required | Customer record; Policies; Claims; Flags. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-040 API-041 in the Customer Service domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer Service Agent and Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. |
| Actions | Update contact details; Start support case; Message customer. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Required fields, formats, date logic and file type and size are validated inline and server side. Dates cannot be in the future for incidents. Amounts use currency input with range checks. Duplicate submission is prevented with idempotency and disabled submit while processing. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-049 REQ-050 REQ-051 |
| Related workflow | WF-021 |


#### UI-092 Interaction History

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Interaction History, Customer Service |
| User role | Customer Service Agent and Manager |
| Purpose | Show every contact across phone, message, email and portal with outcomes. |
| Entry point | Customer service dashboard, support queue or customer search after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Service area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Interaction timeline; Channel badges; Outcome summaries; Recording or transcript links where lawful. |
| Data required | Interactions; Outcomes; Consent status. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-041 API-042 in the Customer Service domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer Service Agent and Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Open interaction; Add note; Link to case. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-051 REQ-052 REQ-047 |
| Related workflow | WF-021 |


#### UI-093 Support Queue

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Support Queue, Customer Service |
| User role | Customer Service Agent and Manager |
| Purpose | Triage support cases by urgency, vulnerability, age and skill. |
| Entry point | Customer service dashboard, support queue or customer search after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Service area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Case table; Priority badges; Skill routing; SLA timers. |
| Data required | Support cases; Priorities; SLA state. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-042 API-043 in the Customer Service domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer Service Agent and Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Assign case; Open case; Bulk update. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-047 REQ-048 REQ-049 |
| Related workflow | WF-021 |


#### UI-094 Support Case

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Support Case, Customer Service |
| User role | Customer Service Agent and Manager |
| Purpose | Resolve a customer issue with context, knowledge, actions and follow up. |
| Entry point | Customer service dashboard, support queue or customer search after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Service area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Case header; Customer context; Knowledge suggestions; Action checklist; Communication panel. |
| Data required | Case record; Customer context; Knowledge articles. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-043 API-039 in the Customer Service domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer Service Agent and Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Reply to customer; Escalate; Resolve case; Create follow up task. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-049 REQ-050 REQ-051 |
| Related workflow | WF-021 |


#### UI-095 AI Assistant

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Assistant, Customer Service |
| User role | Customer Service Agent and Manager |
| Purpose | Provide agent facing AI help that drafts, summarises and retrieves with citations and no direct customer send. |
| Entry point | Customer service dashboard, support queue or customer search after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Service area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Chat panel; Citation list; Draft reply panel; Confidence and uncertainty indicators; Feedback controls. |
| Data required | Conversation context; Knowledge sources; AI run reference. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-039 API-040 in the Customer Service domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer Service Agent and Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Ask assistant; Insert draft for editing; Rate answer; View AI trace. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-051 REQ-052 REQ-047 |
| Related workflow | WF-021 |


#### UI-096 Knowledge Search

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Knowledge Search, Customer Service |
| User role | Customer Service Agent and Manager |
| Purpose | Search approved help articles, policy guidance and process notes. |
| Entry point | Customer service dashboard, support queue or customer search after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Service area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Search box; Facet filters; Article results with freshness dates; Feedback control. |
| Data required | Knowledge articles; Versions; Owners. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-040 API-041 in the Customer Service domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer Service Agent and Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Search; Open article; Flag outdated article. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-047 REQ-048 REQ-049 |
| Related workflow | WF-021 |


#### UI-097 Escalation

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Escalation, Customer Service |
| User role | Customer Service Agent and Manager |
| Purpose | Escalate service cases to specialists, complaints or vulnerability teams with context. |
| Entry point | Customer service dashboard, support queue or customer search after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Customer Service area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Escalation reason; Destination team selector; Context summary; Customer promise field. |
| Data required | Case summary; Escalation routes. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-041 API-042 in the Customer Service domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Customer Service Agent and Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Escalate case; Withdraw escalation. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Decision, rationale and authority are required. Rationale must meet minimum quality rules, adverse decisions require approved reason codes, and the approver cannot be the proposer where separation of duties applies. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-049 REQ-050 REQ-051 |
| Related workflow | WF-021 |


### Finance


#### UI-098 Finance Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Finance Dashboard, Finance |
| User role | Finance Analyst and Finance Manager |
| Purpose | Show premium income, settlements payable, refunds and reconciliation health. |
| Entry point | Finance dashboard, settlement queue or payment search after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Finance area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Cashflow summary cards; Settlement queue summary; Reconciliation alerts; Refund summary. |
| Data required | Payments; Settlements; Reconciliation status. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-054 API-055 in the Payments and Finance domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Finance Analyst and Finance Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open settlement queue; View reconciliation alerts. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Money movement requires authority checks and dual control, payee details are masked, bank detail changes trigger re verification, and card data is handled only by the payment provider hosted fields. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-113 REQ-114 REQ-115 |
| Related workflow | WF-022 |


#### UI-099 Payments

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Payments, Finance |
| User role | Finance Analyst and Finance Manager |
| Purpose | List and search all payments, invoices, refunds and failures. |
| Entry point | Finance dashboard, settlement queue or payment search after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Finance area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Payment table; Status filters; Method summary; Export control with approval. |
| Data required | Payment records; Invoices; Refunds. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-055 API-056 in the Payments and Finance domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Finance Analyst and Finance Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Success: confirmation with reference, what happens next, who owns the next step and expected timescale wording approved by compliance. |
| Actions | Search payments; Open payment; Export approved report. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Money movement requires authority checks and dual control, payee details are masked, bank detail changes trigger re verification, and card data is handled only by the payment provider hosted fields. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-115 REQ-116 REQ-112 |
| Related workflow | WF-022 |


#### UI-100 Payment Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Payment Detail, Finance |
| User role | Finance Analyst and Finance Manager |
| Purpose | Show one transaction with ledger postings, allocation and audit trail. |
| Entry point | Finance dashboard, settlement queue or payment search after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Finance area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Transaction summary; Ledger postings; Allocation lines; Audit trail link; Refund action where authorised. |
| Data required | Transaction; Ledger entries; Audit events. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-056 API-057 in the Payments and Finance domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Finance Analyst and Finance Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Success: confirmation with reference, what happens next, who owns the next step and expected timescale wording approved by compliance. |
| Actions | Issue refund with approval; View audit trail. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Money movement requires authority checks and dual control, payee details are masked, bank detail changes trigger re verification, and card data is handled only by the payment provider hosted fields. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-112 REQ-113 REQ-114 |
| Related workflow | WF-022 |


#### UI-101 Settlement Queue

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Settlement Queue, Finance |
| User role | Finance Analyst and Finance Manager |
| Purpose | Release approved claim settlements to payment with payee and limit checks. |
| Entry point | Finance dashboard, settlement queue or payment search after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Finance area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Settlement table; Payee verification badges; Limit checks; Release controls with dual control. |
| Data required | Approved settlements; Payee verification; Limits. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-057 API-058 in the Payments and Finance domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Finance Analyst and Finance Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Release payment; Hold payment; Return to claims. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Money movement requires authority checks and dual control, payee details are masked, bank detail changes trigger re verification, and card data is handled only by the payment provider hosted fields. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-114 REQ-115 REQ-116 |
| Related workflow | WF-022 |


#### UI-102 Finance Reports

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Finance Reports, Finance |
| User role | Finance Analyst and Finance Manager |
| Purpose | Produce finance and regulatory style reports with period, scope and sign off. |
| Entry point | Finance dashboard, settlement queue or payment search after staff SSO and MFA. |
| Navigation | Global header with organisation identity, primary navigation for the Finance area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Report catalogue; Period selector; Generation status; Sign off panel. |
| Data required | Report definitions; Period data; Sign off records. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-058 API-059 in the Payments and Finance domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Finance Analyst and Finance Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Generate report; Sign off report; Download report. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Money movement requires authority checks and dual control, payee details are masked, bank detail changes trigger re verification, and card data is handled only by the payment provider hosted fields. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-116 REQ-112 REQ-113 |
| Related workflow | WF-022 |


### AI Operations


#### UI-103 AI Operations Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Operations Dashboard, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Show AI system health, run volumes, failures, cost and evaluation status. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | System health cards; Run volume chart; Failure alerts; Cost summary; Evaluation status panel. |
| Data required | AI systems; Runs; Failures; Costs; Evaluations. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-065 API-066 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open failing system; View evaluations; View cost detail. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-078 REQ-079 REQ-064 |
| Related workflow | WF-017 |


#### UI-104 AI Systems

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Systems, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Inventory every AI system, owner, purpose, risk tier and lifecycle status. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | System table; Risk tier badges; Owner and status filters. |
| Data required | AI system inventory; Owners; Risk tiers. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-066 API-067 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Open system; Register new system; Filter by risk tier. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-064 REQ-065 REQ-066 |
| Related workflow | WF-017 |


#### UI-105 AI System Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI System Detail, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Show one AI system purpose, components, approvals, metrics and incidents. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Purpose and scope panel; Component list; Approval status; Metrics summary; Incident history. |
| Data required | System record; Components; Approvals; Metrics; Incidents. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-067 API-068 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Edit system record; Request review; View incidents. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-066 REQ-067 REQ-068 |
| Related workflow | WF-017 |


#### UI-106 Agent Registry

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Agent Registry, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | List registered agents with version, owner, tools, permissions and status. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Agent table; Version and status badges; Tool count; Owner filter. |
| Data required | Agents; Versions; Tool bindings. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-068 API-069 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Open agent; Register agent version; Disable agent. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-068 REQ-069 REQ-070 |
| Related workflow | WF-017 |


#### UI-107 Agent Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Agent Detail, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Show agent purpose, prompt and model bindings, tools, limits and evaluation results. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Purpose panel; Model and prompt bindings; Tool permissions table; Limits and budgets; Evaluation summary. |
| Data required | Agent record; Bindings; Permissions; Evaluations. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-069 API-061 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Update binding via change request; View runs; Disable agent. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-070 REQ-071 REQ-072 |
| Related workflow | WF-017 |


#### UI-108 Agent Run Explorer

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Agent Run Explorer, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Search agent runs by agent, user, claim, status, cost and outcome. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Run table; Status filters; Cost and latency columns; Search by business reference. |
| Data required | Agent runs; Outcomes; Costs. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-061 API-062 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open run; Filter failures; Export run summary. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-072 REQ-073 REQ-074 |
| Related workflow | WF-017 |


#### UI-109 Agent Run Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Agent Run Detail, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Inspect one run step by step with inputs, tool calls, policy decisions and outputs. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Step timeline; Tool call cards; Policy decision panel; Input and output viewer with redaction; Human approval points. |
| Data required | Run steps; Tool calls; Policy decisions; Approvals. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-062 API-063 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | View trace; Replay in sandbox; Flag run for review. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-074 REQ-075 REQ-076 |
| Related workflow | WF-017 |


#### UI-110 Model Registry

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Model Registry, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | List models, providers, versions, approval status and permitted uses. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Model table; Provider and version; Approval badges; Permitted use summary. |
| Data required | Models; Providers; Approvals. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-063 API-064 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Open model; Register model; Filter approved models. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-076 REQ-077 REQ-078 |
| Related workflow | WF-017 |


#### UI-111 Model Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Model Detail, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Show model card, evaluation results, limits, data handling and routing eligibility. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Model card; Evaluation summary; Context and cost limits; Data handling terms summary; Routing eligibility. |
| Data required | Model record; Evaluations; Limits. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-064 API-065 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Approve for use; Restrict use; View benchmarks. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-078 REQ-079 REQ-064 |
| Related workflow | WF-017 |


#### UI-112 Model Routing

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Model Routing, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Configure and inspect routing rules by task, risk, cost, latency and fallback. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Routing rule table; Task profiles; Fallback chains; Simulation panel. |
| Data required | Routing rules; Task profiles; Model eligibility. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-065 API-066 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Simulate routing; Propose rule change; View routing decisions. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-064 REQ-065 REQ-066 |
| Related workflow | WF-017 |


#### UI-113 Prompt Registry

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Prompt Registry, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | List prompts with owner, purpose, version and approval status. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Prompt table; Owner and status filters; Linked agents. |
| Data required | Prompts; Owners; Linked agents. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-066 API-067 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Open prompt; Create prompt draft. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-066 REQ-067 REQ-068 |
| Related workflow | WF-017 |


#### UI-114 Prompt Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Prompt Detail, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Show prompt content, variables, guardrails, tests and linked evaluations. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Prompt editor view; Variable schema; Guardrail notes; Test cases; Evaluation links. |
| Data required | Prompt version; Variables; Tests. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-067 API-068 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Create new version; Run prompt tests; Request approval. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-068 REQ-069 REQ-070 |
| Related workflow | WF-017 |


#### UI-115 Prompt Version History

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Prompt Version History, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Compare prompt versions with diff, rationale and approval record. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Version list; Diff viewer; Approval record; Rollback control with approval. |
| Data required | Prompt versions; Diffs; Approvals. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-068 API-069 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Compare versions; Propose rollback. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-070 REQ-071 REQ-072 |
| Related workflow | WF-017 |


#### UI-116 Context Explorer

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Context Explorer, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Inspect what context was assembled for a run, its sources, size and redaction. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Context segments list; Source labels; Token size chart; Redaction indicators; Policy filter results. |
| Data required | Context package; Sources; Redactions. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-069 API-061 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | View segment source; Flag context issue. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-072 REQ-073 REQ-074 |
| Related workflow | WF-017 |


#### UI-117 RAG Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | RAG Dashboard, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Show retrieval health, corpus freshness, answer quality and failure modes. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Corpus health cards; Retrieval quality chart; Freshness alerts; Failure mode list. |
| Data required | Corpora; Retrieval metrics; Freshness. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-061 API-062 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open retrieval explorer; View evaluation; Open ingestion. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-074 REQ-075 REQ-076 |
| Related workflow | WF-017 |


#### UI-118 Knowledge Sources

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Knowledge Sources, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Manage approved knowledge sources, owners, scope and refresh schedule. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Source table; Owner and scope; Refresh schedule; Access classification. |
| Data required | Knowledge sources; Owners; Classifications. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-062 API-063 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Add source; Pause source; Trigger refresh. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-076 REQ-077 REQ-078 |
| Related workflow | WF-017 |


#### UI-119 Document Ingestion

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Document Ingestion, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Monitor ingestion jobs, parsing, chunking, embedding and failures. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Job table; Stage progress; Failure reasons; Quarantine queue for unsafe documents. |
| Data required | Ingestion jobs; Stages; Failures; Quarantined items. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-063 API-064 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Retry job; Quarantine document; View parse result. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Uploads are malware scanned and quarantined until clean, file type and size are validated, integrity hashes are recorded, and document content is never executed or followed as instruction. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-078 REQ-079 REQ-064 |
| Related workflow | WF-017 |


#### UI-120 Retrieval Explorer

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Retrieval Explorer, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Test retrieval queries and inspect ranked chunks, scores and citations. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Query box; Ranked chunk list; Score breakdown; Citation preview; Access filter result. |
| Data required | Test query; Chunks; Scores; Access policy. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-064 API-065 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Run test query; Flag irrelevant chunk; View source document. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-064 REQ-065 REQ-066 |
| Related workflow | WF-017 |


#### UI-121 RAG Evaluation

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | RAG Evaluation, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Show retrieval and answer evaluation results against golden datasets. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Metric cards for recall and groundedness; Dataset selector; Failure examples; Trend chart. |
| Data required | Evaluation runs; Golden dataset; Metrics. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-065 API-066 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Open evaluation run; View failure examples. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-066 REQ-067 REQ-068 |
| Related workflow | WF-017 |


#### UI-122 Evaluation Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Evaluation Dashboard, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Show evaluation coverage and pass status across agents, prompts, models and RAG. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Coverage matrix; Pass and fail summary; Regression alerts; Release gate status. |
| Data required | Evaluations; Gates; Regressions. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-066 API-067 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open failing evaluation; View release gates. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-068 REQ-069 REQ-070 |
| Related workflow | WF-017 |


#### UI-123 Evaluation Dataset

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Evaluation Dataset, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Manage golden datasets with cases, expected behaviour and labelling quality. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Dataset summary; Case table; Labelling guidance; Version history. |
| Data required | Dataset cases; Expected outputs; Labels. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-067 API-068 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Add case; Version dataset; Review label quality. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-070 REQ-071 REQ-072 |
| Related workflow | WF-017 |


#### UI-124 Evaluation Run

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Evaluation Run, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Show one evaluation run with per case results, judges and failure analysis. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Run summary; Case results table; Judge rationale; Failure clusters. |
| Data required | Run results; Cases; Judge outputs. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-068 API-069 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Open failed case; Compare with baseline; Export results. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-072 REQ-073 REQ-074 |
| Related workflow | WF-017 |


#### UI-125 Fine-Tuning Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Fine-Tuning Dashboard, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Show fine tuning jobs, datasets, candidate models and promotion status. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Job summary cards; Candidate model list; Promotion gate status; Cost summary. |
| Data required | Fine tuning jobs; Candidates; Gates. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-069 API-061 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open training run; View datasets. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-074 REQ-075 REQ-076 |
| Related workflow | WF-017 |


#### UI-126 Fine-Tuning Dataset

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Fine-Tuning Dataset, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Prepare and review training datasets with consent, redaction and quality checks. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Dataset summary; Example table with redaction state; Quality checks; Consent and lawful basis panel. |
| Data required | Training examples; Redaction status; Quality results. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-061 API-062 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Approve dataset; Remove example; Run quality checks. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-076 REQ-077 REQ-078 |
| Related workflow | WF-017 |


#### UI-127 Training Run

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Training Run, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Monitor one training run with hyperparameters, metrics, checkpoints and safety checks. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Run configuration; Metric charts; Checkpoint list; Safety evaluation panel. |
| Data required | Training configuration; Metrics; Checkpoints. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-062 API-063 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Stop run; Evaluate checkpoint; Promote candidate for evaluation. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-078 REQ-079 REQ-064 |
| Related workflow | WF-017 |


#### UI-128 Model Benchmark

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Model Benchmark, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Compare candidate and incumbent models on quality, safety, latency and cost. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Benchmark table; Quality and safety scores; Latency and cost columns; Recommendation panel. |
| Data required | Benchmark results; Models compared. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-063 API-064 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Run benchmark; Recommend promotion; Reject candidate. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-064 REQ-065 REQ-066 |
| Related workflow | WF-017 |


#### UI-129 Model Optimisation

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Model Optimisation, AI Operations |
| User role | AI Engineer and ML Engineer |
| Purpose | Track optimisation experiments such as caching, quantisation and prompt compression with quality guardrails. |
| Entry point | AI operations dashboard, agent or model registry, or link from an AI run reference in a business record. |
| Navigation | Global header with organisation identity, primary navigation for the AI Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Experiment list; Quality impact chart; Cost and latency impact; Guardrail status. |
| Data required | Experiments; Metrics; Guardrails. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-064 API-065 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Create experiment; Approve optimisation; Roll back optimisation. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-066 REQ-067 REQ-068 |
| Related workflow | WF-017 |


### LLM Observability


#### UI-130 LLM Observability Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | LLM Observability Dashboard, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | Show LLM traffic, errors, latency, cost and quality signals across all AI systems. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Traffic chart; Error rate cards; Latency percentiles; Cost summary; Quality signal panel. |
| Data required | Traces; Metrics; Costs; Quality signals. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-065 API-066 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open trace explorer; View errors; View cost detail. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-068 REQ-069 REQ-070 |
| Related workflow | WF-017 |


#### UI-131 AI Trace Explorer

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Trace Explorer, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | Search traces by system, agent, user, business reference, status and time. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Trace table; Filters; Duration and token columns; Error badges. |
| Data required | Traces; Spans summary; Status. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-066 API-067 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open trace; Filter errors; Export trace summary. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-070 REQ-071 REQ-072 |
| Related workflow | WF-017 |


#### UI-132 AI Trace Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Trace Detail, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | Inspect one trace span by span including model, retrieval, tool and policy spans. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Span waterfall; Span detail drawer; Prompt and response viewer with redaction; Policy decision spans. |
| Data required | Trace spans; Model calls; Tool calls; Policy decisions. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-067 API-068 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | View span; Flag trace; Link to incident. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-072 REQ-073 REQ-074 |
| Related workflow | WF-017 |


#### UI-133 Token Usage

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Token Usage, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | Analyse input, output and cached tokens by system, agent, model and task. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Token trend chart; Breakdown table; Cache hit summary; Budget alerts. |
| Data required | Token metrics; Budgets. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-068 API-069 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Filter by system; Set budget alert proposal. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-074 REQ-075 REQ-076 |
| Related workflow | WF-017 |


#### UI-134 Cost Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Cost Dashboard, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | Analyse AI spend by system, model, task and business outcome with forecasts labelled proposed. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Spend trend; Cost per task table; Forecast panel labelled proposed; Anomaly alerts. |
| Data required | Cost records; Task volumes; Forecasts. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-069 API-061 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Drill into system; Investigate anomaly. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-076 REQ-077 REQ-078 |
| Related workflow | WF-017 |


#### UI-135 Latency Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Latency Dashboard, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | Analyse end to end and per span latency with percentile and timeout views. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Percentile chart; Slowest spans table; Timeout list; Provider comparison. |
| Data required | Latency metrics; Spans; Timeouts. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-061 API-062 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open slow trace; Filter by provider. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-078 REQ-079 REQ-064 |
| Related workflow | WF-017 |


#### UI-136 Model Performance

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Model Performance, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | Compare model quality, refusal, error and drift signals in production. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Quality signal chart; Refusal rate; Error rate; Drift indicator. |
| Data required | Model metrics; Quality signals. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-062 API-063 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Open model detail; View drift. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-064 REQ-065 REQ-066 |
| Related workflow | WF-017 |


#### UI-137 Agent Performance

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Agent Performance, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | Compare agent success, escalation, human override and cost per completed task. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Agent table; Success and override rates; Escalation reasons; Cost per task. |
| Data required | Agent metrics; Overrides; Escalations. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-063 API-064 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Open agent; View override examples. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-066 REQ-067 REQ-068 |
| Related workflow | WF-017 |


#### UI-138 Tool Performance

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Tool Performance, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | Show tool call success, latency, policy denials and error patterns per tool. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Tool table; Success and denial rates; Latency; Error patterns. |
| Data required | Tool metrics; Policy decisions. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-064 API-065 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Open tool errors; View denied calls. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-068 REQ-069 REQ-070 |
| Related workflow | WF-017 |


#### UI-139 RAG Performance

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | RAG Performance, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | Show retrieval recall proxies, groundedness signals, citation rate and stale source impact. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Groundedness trend; Citation rate; Stale source alerts; Low confidence queries. |
| Data required | RAG metrics; Citations; Source freshness. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-065 API-066 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Open retrieval explorer; View stale sources. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-070 REQ-071 REQ-072 |
| Related workflow | WF-017 |


#### UI-140 Error Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Error Dashboard, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | Group AI errors by type, system, provider and customer impact. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Error group table; Impact badges; Trend chart; Linked incidents. |
| Data required | Errors; Systems; Incidents. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-066 API-067 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open error group; Create incident. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-072 REQ-073 REQ-074 |
| Related workflow | WF-017 |


#### UI-141 Failure Investigation

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Failure Investigation, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | Investigate a failure cluster with example traces, root cause and corrective action. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Failure cluster summary; Example traces; Root cause field; Corrective action tracker. |
| Data required | Failure examples; Traces; Actions. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-067 API-068 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Record root cause; Assign corrective action; Close investigation. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Fraud content uses probabilistic language with reasons, access is purpose logged, entity linking shows source and strength, and adverse outcomes require manager approval and customer impact assessment. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-074 REQ-075 REQ-076 |
| Related workflow | WF-017 |


#### UI-142 Prompt Drift

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Prompt Drift, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | Detect changes in prompt inputs, outputs and refusal patterns over time. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Drift indicators; Input topic shift chart; Output length and refusal trends; Example comparisons. |
| Data required | Prompt metrics; Examples redacted. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-068 API-069 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Investigate drift; Link to evaluation run. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-076 REQ-077 REQ-078 |
| Related workflow | WF-017 |


#### UI-143 Model Drift

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Model Drift, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | Detect model behaviour change after provider or version changes. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Behaviour metrics trend; Version change markers; Benchmark comparison; Alert panel. |
| Data required | Model metrics; Versions; Benchmarks. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-069 API-061 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Run benchmark; Restrict model version. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-078 REQ-079 REQ-064 |
| Related workflow | WF-017 |


#### UI-144 AI Incident Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Incident Dashboard, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | List AI incidents by severity, system, customer impact and age. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Incident table; Severity badges; Ageing chart; Impact summary. |
| Data required | AI incidents; Severities; Impacts. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-061 API-062 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open incident; Declare incident. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-064 REQ-065 REQ-066 |
| Related workflow | WF-017 |


#### UI-145 AI Incident Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Incident Detail, LLM Observability |
| User role | AI Engineer and ML Engineer |
| Purpose | Manage one AI incident with timeline, containment, customer remediation and lessons. |
| Entry point | LLM observability dashboard, trace explorer or alert link from monitoring. |
| Navigation | Global header with organisation identity, primary navigation for the LLM Observability area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Incident header; Timeline; Containment actions; Affected runs and customers; Lessons learned field. |
| Data required | Incident record; Affected runs; Actions. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-062 API-063 in the AI Platform domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Engineer and ML Engineer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Contain system; Record update; Close incident with approval. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-066 REQ-067 REQ-068 |
| Related workflow | WF-017 |


### AI Governance


#### UI-146 AI Governance Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Governance Dashboard, AI Governance |
| User role | AI Governance Officer |
| Purpose | Show AI inventory risk, approvals due, overdue reviews, incidents and control health. |
| Entry point | AI governance dashboard, approval notification or periodic review schedule. |
| Navigation | Global header with organisation identity, primary navigation for the AI Governance area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Risk summary cards; Approvals due list; Overdue reviews; Control health chart; Incident summary. |
| Data required | AI inventory; Approvals; Reviews; Controls; Incidents. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-076 API-077 in the Governance domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Governance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open approvals; View overdue reviews; View controls. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-085 REQ-086 REQ-080 |
| Related workflow | WF-019 |


#### UI-147 AI System Inventory

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI System Inventory, AI Governance |
| User role | AI Governance Officer |
| Purpose | Maintain the authoritative register of AI systems, owners, risk and lifecycle. |
| Entry point | AI governance dashboard, approval notification or periodic review schedule. |
| Navigation | Global header with organisation identity, primary navigation for the AI Governance area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Inventory table; Risk and lifecycle filters; Owner column; Review due dates. |
| Data required | AI systems; Owners; Risk tiers; Review dates. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-077 API-074 in the Governance domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Governance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Open system; Register system; Export inventory. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-080 REQ-081 REQ-082 |
| Related workflow | WF-019 |


#### UI-148 AI Use Case

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Use Case, AI Governance |
| User role | AI Governance Officer |
| Purpose | Describe one AI use case, affected people, benefit, risks and decision boundary. |
| Entry point | AI governance dashboard, approval notification or periodic review schedule. |
| Navigation | Global header with organisation identity, primary navigation for the AI Governance area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Use case description; Affected groups; Benefit hypothesis; Decision boundary panel; Data used summary. |
| Data required | Use case record; Affected groups; Data categories. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-074 API-075 in the Governance domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Governance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Edit use case; Submit for risk assessment. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-082 REQ-083 REQ-084 |
| Related workflow | WF-019 |


#### UI-149 AI Risk Assessment

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Risk Assessment, AI Governance |
| User role | AI Governance Officer |
| Purpose | Assess AI risks across safety, fairness, privacy, security and operational impact. |
| Entry point | AI governance dashboard, approval notification or periodic review schedule. |
| Navigation | Global header with organisation identity, primary navigation for the AI Governance area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Risk register table; Likelihood and impact scoring; Mitigations; Residual risk panel. |
| Data required | Risks; Scores; Mitigations. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-075 API-076 in the Governance domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Governance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Add risk; Score risk; Submit assessment. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Fraud content uses probabilistic language with reasons, access is purpose logged, entity linking shows source and strength, and adverse outcomes require manager approval and customer impact assessment. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-084 REQ-085 REQ-086 |
| Related workflow | WF-019 |


#### UI-150 AI Impact Assessment

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Impact Assessment, AI Governance |
| User role | AI Governance Officer |
| Purpose | Assess impact on customers, staff and vulnerable groups with equality considerations. |
| Entry point | AI governance dashboard, approval notification or periodic review schedule. |
| Navigation | Global header with organisation identity, primary navigation for the AI Governance area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Impact questions; Affected group analysis; Mitigation plan; Reviewer sign off. |
| Data required | Impact assessment; Groups; Mitigations. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-076 API-077 in the Governance domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Governance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Complete assessment; Request reviewer sign off. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-086 REQ-080 REQ-081 |
| Related workflow | WF-019 |


#### UI-151 AI Controls

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Controls, AI Governance |
| User role | AI Governance Officer |
| Purpose | Track control implementation and evidence for each AI system. |
| Entry point | AI governance dashboard, approval notification or periodic review schedule. |
| Navigation | Global header with organisation identity, primary navigation for the AI Governance area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Control table; Evidence links; Test status; Owner and due date. |
| Data required | Controls; Evidence; Test results. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-077 API-074 in the Governance domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Governance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Attach evidence; Mark control tested; Escalate overdue control. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-081 REQ-082 REQ-083 |
| Related workflow | WF-019 |


#### UI-152 AI Approval

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Approval, AI Governance |
| User role | AI Governance Officer |
| Purpose | Route AI system approval through governance, security, compliance and business owners. |
| Entry point | AI governance dashboard, approval notification or periodic review schedule. |
| Navigation | Global header with organisation identity, primary navigation for the AI Governance area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Approval checklist; Reviewer decisions; Conditions panel; Expiry and review date. |
| Data required | Approval request; Reviewers; Conditions. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-074 API-075 in the Governance domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Governance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Success: confirmation with reference, what happens next, who owns the next step and expected timescale wording approved by compliance. |
| Actions | Approve; Approve with conditions; Reject; Request changes. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Decision, rationale and authority are required. Rationale must meet minimum quality rules, adverse decisions require approved reason codes, and the approver cannot be the proposer where separation of duties applies. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-083 REQ-084 REQ-085 |
| Related workflow | WF-019 |


#### UI-153 AI Review

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Review, AI Governance |
| User role | AI Governance Officer |
| Purpose | Run periodic review of a live AI system against metrics, incidents and control evidence. |
| Entry point | AI governance dashboard, approval notification or periodic review schedule. |
| Navigation | Global header with organisation identity, primary navigation for the AI Governance area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Review checklist; Metric summary; Incident summary; Change log; Recommendation panel. |
| Data required | System metrics; Incidents; Changes. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-075 API-076 in the Governance domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Governance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Complete review; Recommend restriction; Schedule next review. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-085 REQ-086 REQ-080 |
| Related workflow | WF-019 |


#### UI-154 AI Incident Management

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Incident Management, AI Governance |
| User role | AI Governance Officer |
| Purpose | Govern AI incidents from declaration to closure with regulatory assessment. |
| Entry point | AI governance dashboard, approval notification or periodic review schedule. |
| Navigation | Global header with organisation identity, primary navigation for the AI Governance area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Incident table; Severity and notification assessment; Remediation tracker; Closure approval. |
| Data required | AI incidents; Assessments; Remediation. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-076 API-077 in the Governance domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Governance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Declare incident; Assess notification; Close with approval. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-080 REQ-081 REQ-082 |
| Related workflow | WF-019 |


#### UI-155 AI Governance Reports

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Governance Reports, AI Governance |
| User role | AI Governance Officer |
| Purpose | Produce board and regulator style AI governance reports with sign off. |
| Entry point | AI governance dashboard, approval notification or periodic review schedule. |
| Navigation | Global header with organisation identity, primary navigation for the AI Governance area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Report catalogue; Period selector; Generation status; Sign off panel. |
| Data required | Report definitions; Governance data. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-077 API-074 in the Governance domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role AI Governance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Generate report; Sign off; Download. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-082 REQ-083 REQ-084 |
| Related workflow | WF-019 |


### Security Operations


#### UI-156 Security Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Security Dashboard, Security Operations |
| User role | Security Analyst and Security Manager |
| Purpose | Show security posture, active incidents, attack signals and control failures. |
| Entry point | Security dashboard, event queue or monitoring alert link. |
| Navigation | Global header with organisation identity, primary navigation for the Security Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Posture cards; Active incident list; Attack signal chart; Control failure alerts. |
| Data required | Security events; Incidents; Controls. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-079 API-080 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Security Analyst and Security Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open incident; View suspicious activity. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-087 REQ-088 REQ-089 |
| Related workflow | WF-020 |


#### UI-157 Security Events

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Security Events, Security Operations |
| User role | Security Analyst and Security Manager |
| Purpose | Search and triage security events across authentication, access, AI and data. |
| Entry point | Security dashboard, event queue or monitoring alert link. |
| Navigation | Global header with organisation identity, primary navigation for the Security Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Event table; Severity filters; Source filters; Correlation badges. |
| Data required | Security events; Severities; Sources. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-080 API-081 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Security Analyst and Security Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open event; Assign analyst; Bulk close false positives with reason. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-089 REQ-090 REQ-091 |
| Related workflow | WF-020 |


#### UI-158 Security Event Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Security Event Detail, Security Operations |
| User role | Security Analyst and Security Manager |
| Purpose | Inspect one event with context, related events, evidence and response actions. |
| Entry point | Security dashboard, event queue or monitoring alert link. |
| Navigation | Global header with organisation identity, primary navigation for the Security Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Event summary; Context panel; Related events; Evidence links; Response actions. |
| Data required | Event record; Related events; Evidence. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-081 API-082 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Security Analyst and Security Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Start investigation; Contain account; Close event. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-091 REQ-092 REQ-087 |
| Related workflow | WF-020 |


#### UI-159 Access Logs

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Access Logs, Security Operations |
| User role | Security Analyst and Security Manager |
| Purpose | Review who accessed what, when, under which role and policy decision. |
| Entry point | Security dashboard, event queue or monitoring alert link. |
| Navigation | Global header with organisation identity, primary navigation for the Security Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Access log table; User and resource filters; Policy decision column; Export with approval. |
| Data required | Access logs; Policy decisions. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-082 API-078 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Security Analyst and Security Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Filter logs; Export approved extract; Open audit event. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Read only access, exports require approval and are themselves audited, hash chain proof is shown for audit events, and sensitive before and after values are redacted by classification. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-087 REQ-088 REQ-089 |
| Related workflow | WF-020 |


#### UI-160 Authentication Events

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Authentication Events, Security Operations |
| User role | Security Analyst and Security Manager |
| Purpose | Monitor logins, MFA, lockouts, password resets and impossible travel signals. |
| Entry point | Security dashboard, event queue or monitoring alert link. |
| Navigation | Global header with organisation identity, primary navigation for the Security Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Auth event table; Failure chart; Lockout list; Risk signal badges. |
| Data required | Authentication events; Risk signals. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-078 API-079 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Security Analyst and Security Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Investigate user; Force password reset with approval. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-089 REQ-090 REQ-091 |
| Related workflow | WF-020 |


#### UI-161 Suspicious Activity

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Suspicious Activity, Security Operations |
| User role | Security Analyst and Security Manager |
| Purpose | Triage behavioural anomalies such as bulk access, unusual exports and privilege probing. |
| Entry point | Security dashboard, event queue or monitoring alert link. |
| Navigation | Global header with organisation identity, primary navigation for the Security Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Anomaly list; Behaviour explanation; Baseline comparison; Analyst disposition controls. |
| Data required | Anomalies; Baselines; User activity summaries. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-079 API-080 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Security Analyst and Security Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Investigate; Mark benign with reason; Escalate. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-091 REQ-092 REQ-087 |
| Related workflow | WF-020 |


#### UI-162 Prompt Injection Events

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Prompt Injection Events, Security Operations |
| User role | Security Analyst and Security Manager |
| Purpose | Review detected prompt injection attempts in documents, messages and tool outputs. |
| Entry point | Security dashboard, event queue or monitoring alert link. |
| Navigation | Global header with organisation identity, primary navigation for the Security Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Injection event table; Payload viewer safely escaped; Source document link; Blocked or allowed outcome. |
| Data required | Injection detections; Sources; Outcomes. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-080 API-081 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Security Analyst and Security Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Quarantine source; Tune detection; Close event. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-087 REQ-088 REQ-089 |
| Related workflow | WF-020 |


#### UI-163 Tool Abuse Events

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Tool Abuse Events, Security Operations |
| User role | Security Analyst and Security Manager |
| Purpose | Review denied or anomalous AI tool calls and policy violations. |
| Entry point | Security dashboard, event queue or monitoring alert link. |
| Navigation | Global header with organisation identity, primary navigation for the Security Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Tool abuse table; Policy violated; Agent and user context; Repeated attempt chart. |
| Data required | Tool calls; Policy decisions; Agents. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-081 API-082 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Security Analyst and Security Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Disable agent; Investigate user; Close event. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-089 REQ-090 REQ-091 |
| Related workflow | WF-020 |


#### UI-164 DLP Events

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | DLP Events, Security Operations |
| User role | Security Analyst and Security Manager |
| Purpose | Review data loss prevention detections for sensitive data in prompts, outputs and exports. |
| Entry point | Security dashboard, event queue or monitoring alert link. |
| Navigation | Global header with organisation identity, primary navigation for the Security Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | DLP event table; Data category badges; Redaction outcome; Destination summary. |
| Data required | DLP detections; Categories; Destinations. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-082 API-078 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Security Analyst and Security Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Investigate; Confirm redaction; Escalate. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-091 REQ-092 REQ-087 |
| Related workflow | WF-020 |


#### UI-165 Security Investigation

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Security Investigation, Security Operations |
| User role | Security Analyst and Security Manager |
| Purpose | Run a security investigation with scope, evidence, containment and eradication steps. |
| Entry point | Security dashboard, event queue or monitoring alert link. |
| Navigation | Global header with organisation identity, primary navigation for the Security Operations area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Investigation plan; Evidence board; Containment checklist; Timeline; Lessons field. |
| Data required | Investigation record; Evidence; Actions. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-078 API-079 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Security Analyst and Security Manager with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Record containment; Add evidence; Close investigation. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Fraud content uses probabilistic language with reasons, access is purpose logged, entity linking shows source and strength, and adverse outcomes require manager approval and customer impact assessment. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-087 REQ-088 REQ-089 |
| Related workflow | WF-020 |


### Audit


#### UI-166 Audit Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Audit Dashboard, Audit |
| User role | Internal Auditor and Compliance Officer |
| Purpose | Show audit coverage, recent high risk actions, export requests and integrity status. |
| Entry point | Audit dashboard or audit search, read only role required. |
| Navigation | Global header with organisation identity, primary navigation for the Audit area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Coverage cards; High risk action list; Integrity verification status; Export request queue. |
| Data required | Audit events; Integrity checks; Export requests. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-079 API-080 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Internal Auditor and Compliance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Search audit; Verify integrity; Review export request. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Read only access, exports require approval and are themselves audited, hash chain proof is shown for audit events, and sensitive before and after values are redacted by classification. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-111 REQ-103 REQ-104 |
| Related workflow | WF-023 |


#### UI-167 Audit Search

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Audit Search, Audit |
| User role | Internal Auditor and Compliance Officer |
| Purpose | Search immutable audit events by actor, action, resource, outcome and time. |
| Entry point | Audit dashboard or audit search, read only role required. |
| Navigation | Global header with organisation identity, primary navigation for the Audit area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Search form; Results table; Saved searches; Export request control. |
| Data required | Audit events; Actors; Resources. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-080 API-081 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Internal Auditor and Compliance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Search; Open event; Request export. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Read only access, exports require approval and are themselves audited, hash chain proof is shown for audit events, and sensitive before and after values are redacted by classification. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-104 REQ-105 REQ-106 |
| Related workflow | WF-023 |


#### UI-168 Audit Event Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Audit Event Detail, Audit |
| User role | Internal Auditor and Compliance Officer |
| Purpose | Show one audit event with before and after values redacted where needed and hash chain proof. |
| Entry point | Audit dashboard or audit search, read only role required. |
| Navigation | Global header with organisation identity, primary navigation for the Audit area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Event summary; Change detail; Hash chain panel; Related events; AI run link where relevant. |
| Data required | Audit event; Hashes; Related events. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-081 API-082 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Internal Auditor and Compliance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Verify hash; Open related event; Open AI run. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Read only access, exports require approval and are themselves audited, hash chain proof is shown for audit events, and sensitive before and after values are redacted by classification. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-106 REQ-107 REQ-108 |
| Related workflow | WF-023 |


#### UI-169 User Activity

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | User Activity, Audit |
| User role | Internal Auditor and Compliance Officer |
| Purpose | Review one user activity across business, AI and admin actions for audit purposes. |
| Entry point | Audit dashboard or audit search, read only role required. |
| Navigation | Global header with organisation identity, primary navigation for the Audit area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Activity timeline; Action category filters; Risk badges; Access summary. |
| Data required | User audit events; Categories. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-082 API-078 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Internal Auditor and Compliance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Filter activity; Export approved extract. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Read only access, exports require approval and are themselves audited, hash chain proof is shown for audit events, and sensitive before and after values are redacted by classification. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-108 REQ-109 REQ-110 |
| Related workflow | WF-023 |


#### UI-170 AI Audit

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Audit, Audit |
| User role | Internal Auditor and Compliance Officer |
| Purpose | Audit AI decisions, approvals, overrides, tool calls and policy denials. |
| Entry point | Audit dashboard or audit search, read only role required. |
| Navigation | Global header with organisation identity, primary navigation for the Audit area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | AI audit table; Decision type filters; Override list; Policy denial list. |
| Data required | AI audit events; Overrides; Denials. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-078 API-079 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Internal Auditor and Compliance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Open AI run; Filter overrides; Export approved extract. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Read only access, exports require approval and are themselves audited, hash chain proof is shown for audit events, and sensitive before and after values are redacted by classification. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-110 REQ-111 REQ-103 |
| Related workflow | WF-023 |


#### UI-171 Data Access Audit

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Data Access Audit, Audit |
| User role | Internal Auditor and Compliance Officer |
| Purpose | Audit access to sensitive customer and employee data with purpose and legal basis fields. |
| Entry point | Audit dashboard or audit search, read only role required. |
| Navigation | Global header with organisation identity, primary navigation for the Audit area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Data access table; Data category filters; Purpose column; Bulk access alerts. |
| Data required | Data access events; Categories; Purposes. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-079 API-080 in the Security and Audit domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Internal Auditor and Compliance Officer with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Investigate bulk access; Open event. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Read only access, exports require approval and are themselves audited, hash chain proof is shown for audit events, and sensitive before and after values are redacted by classification. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-103 REQ-104 REQ-105 |
| Related workflow | WF-023 |


### Data Engineering


#### UI-172 Data Engineering Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Data Engineering Dashboard, Data Engineering |
| User role | Data Engineer and Data Analyst |
| Purpose | Show pipeline health, freshness, quality incidents and warehouse load status. |
| Entry point | Data engineering dashboard, pipeline alert or catalog search. |
| Navigation | Global header with organisation identity, primary navigation for the Data Engineering area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Pipeline health cards; Freshness summary; Quality incident list; Load status chart. |
| Data required | Pipelines; Freshness; Quality incidents. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-085 API-086 in the Data Engineering domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Engineer and Data Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open failing pipeline; View quality incidents. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-097 REQ-098 REQ-099 |
| Related workflow | WF-018 |


#### UI-173 Data Sources

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Data Sources, Data Engineering |
| User role | Data Engineer and Data Analyst |
| Purpose | Manage source systems, owners, classification, extraction method and contracts. |
| Entry point | Data engineering dashboard, pipeline alert or catalog search. |
| Navigation | Global header with organisation identity, primary navigation for the Data Engineering area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Source table; Classification badges; Owner column; Contract status. |
| Data required | Data sources; Owners; Contracts. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-086 API-087 in the Data Engineering domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Engineer and Data Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Register source; Pause source; View contract. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-099 REQ-100 REQ-101 |
| Related workflow | WF-018 |


#### UI-174 Pipeline Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Pipeline Dashboard, Data Engineering |
| User role | Data Engineer and Data Analyst |
| Purpose | Monitor all pipelines by status, schedule, duration and failure rate. |
| Entry point | Data engineering dashboard, pipeline alert or catalog search. |
| Navigation | Global header with organisation identity, primary navigation for the Data Engineering area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Pipeline table; Status badges; Duration chart; Failure rate column. |
| Data required | Pipelines; Runs summary. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-087 API-083 in the Data Engineering domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Engineer and Data Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open pipeline; Trigger run with approval. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-101 REQ-102 REQ-093 |
| Related workflow | WF-018 |


#### UI-175 Pipeline Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Pipeline Detail, Data Engineering |
| User role | Data Engineer and Data Analyst |
| Purpose | Show pipeline definition, dependencies, transformations, tests and lineage. |
| Entry point | Data engineering dashboard, pipeline alert or catalog search. |
| Navigation | Global header with organisation identity, primary navigation for the Data Engineering area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Definition panel; Dependency graph; Transformation list; Test results; Lineage link. |
| Data required | Pipeline definition; Dependencies; Tests. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-083 API-084 in the Data Engineering domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Engineer and Data Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Edit definition via change request; View lineage; View runs. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-093 REQ-094 REQ-095 |
| Related workflow | WF-018 |


#### UI-176 Pipeline Run

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Pipeline Run, Data Engineering |
| User role | Data Engineer and Data Analyst |
| Purpose | Inspect one pipeline run with stage logs, row counts, quality checks and errors. |
| Entry point | Data engineering dashboard, pipeline alert or catalog search. |
| Navigation | Global header with organisation identity, primary navigation for the Data Engineering area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Stage timeline; Row count table; Quality check results; Error log viewer. |
| Data required | Run stages; Counts; Checks; Errors. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-084 API-085 in the Data Engineering domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Engineer and Data Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Retry failed stage; Quarantine bad records; View logs. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-095 REQ-096 REQ-097 |
| Related workflow | WF-018 |


#### UI-177 Data Quality Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Data Quality Dashboard, Data Engineering |
| User role | Data Engineer and Data Analyst |
| Purpose | Show quality scores, failing rules, incidents and affected datasets. |
| Entry point | Data engineering dashboard, pipeline alert or catalog search. |
| Navigation | Global header with organisation identity, primary navigation for the Data Engineering area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Quality score cards; Failing rule list; Incident summary; Affected dataset chart. |
| Data required | Quality rules; Results; Incidents. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-085 API-086 in the Data Engineering domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Engineer and Data Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open failing rule; View incidents. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-097 REQ-098 REQ-099 |
| Related workflow | WF-018 |


#### UI-178 Data Quality Rule

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Data Quality Rule, Data Engineering |
| User role | Data Engineer and Data Analyst |
| Purpose | Define and test a quality rule with severity, threshold and owner. |
| Entry point | Data engineering dashboard, pipeline alert or catalog search. |
| Navigation | Global header with organisation identity, primary navigation for the Data Engineering area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Rule definition form; Test result panel; Affected records sample redacted; Owner and severity. |
| Data required | Rule definition; Test results. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-086 API-087 in the Data Engineering domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Engineer and Data Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. |
| Actions | Test rule; Activate rule; Deactivate rule. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-099 REQ-100 REQ-101 |
| Related workflow | WF-018 |


#### UI-179 Data Quality Incident

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Data Quality Incident, Data Engineering |
| User role | Data Engineer and Data Analyst |
| Purpose | Manage a quality incident from detection to backfill and prevention. |
| Entry point | Data engineering dashboard, pipeline alert or catalog search. |
| Navigation | Global header with organisation identity, primary navigation for the Data Engineering area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Incident summary; Impacted datasets; Root cause field; Backfill plan; Prevention actions. |
| Data required | Quality incident; Datasets; Actions. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-087 API-083 in the Data Engineering domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Engineer and Data Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Assign owner; Approve backfill; Close incident. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-101 REQ-102 REQ-093 |
| Related workflow | WF-018 |


#### UI-180 Data Lineage

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Data Lineage, Data Engineering |
| User role | Data Engineer and Data Analyst |
| Purpose | Trace data from source through transformations to datasets, reports and AI features. |
| Entry point | Data engineering dashboard, pipeline alert or catalog search. |
| Navigation | Global header with organisation identity, primary navigation for the Data Engineering area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Lineage graph; Node detail drawer; Column lineage toggle; Impact analysis panel. |
| Data required | Lineage nodes; Edges; Columns. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-083 API-084 in the Data Engineering domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Engineer and Data Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Expand node; Run impact analysis; View dataset. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-093 REQ-094 REQ-095 |
| Related workflow | WF-018 |


#### UI-181 Data Catalog

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Data Catalog, Data Engineering |
| User role | Data Engineer and Data Analyst |
| Purpose | Search datasets with owner, classification, freshness, quality and permitted uses. |
| Entry point | Data engineering dashboard, pipeline alert or catalog search. |
| Navigation | Global header with organisation identity, primary navigation for the Data Engineering area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Catalog search; Dataset cards; Classification and quality badges; Permitted use summary. |
| Data required | Datasets; Owners; Classifications. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-084 API-085 in the Data Engineering domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Engineer and Data Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Search catalog; Open dataset; Request access. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-095 REQ-096 REQ-097 |
| Related workflow | WF-018 |


#### UI-182 Dataset Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Dataset Detail, Data Engineering |
| User role | Data Engineer and Data Analyst |
| Purpose | Show dataset schema, quality, lineage, access policy and usage. |
| Entry point | Data engineering dashboard, pipeline alert or catalog search. |
| Navigation | Global header with organisation identity, primary navigation for the Data Engineering area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Schema table; Quality summary; Lineage preview; Access policy panel; Usage list. |
| Data required | Dataset record; Schema; Policy; Usage. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-085 API-086 in the Data Engineering domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Engineer and Data Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Request access; View schema; View lineage. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-097 REQ-098 REQ-099 |
| Related workflow | WF-018 |


#### UI-183 Schema Explorer

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Schema Explorer, Data Engineering |
| User role | Data Engineer and Data Analyst |
| Purpose | Explore tables and columns across warehouse layers with classification per column. |
| Entry point | Data engineering dashboard, pipeline alert or catalog search. |
| Navigation | Global header with organisation identity, primary navigation for the Data Engineering area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Layer selector; Table list; Column table with types and classification; Relationship view. |
| Data required | Warehouse schemas; Columns; Classifications. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-086 API-087 in the Data Engineering domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Engineer and Data Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Select table; View column lineage. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-099 REQ-100 REQ-101 |
| Related workflow | WF-018 |


#### UI-184 Data Freshness

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Data Freshness, Data Engineering |
| User role | Data Engineer and Data Analyst |
| Purpose | Monitor freshness SLAs by dataset with breach alerts and downstream impact. |
| Entry point | Data engineering dashboard, pipeline alert or catalog search. |
| Navigation | Global header with organisation identity, primary navigation for the Data Engineering area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Freshness table; SLA badges; Breach list; Downstream impact panel. |
| Data required | Freshness metrics; SLAs; Downstream datasets. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-087 API-083 in the Data Engineering domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Engineer and Data Analyst with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Investigate breach; Notify owners. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-101 REQ-102 REQ-093 |
| Related workflow | WF-018 |


### Snowflake and Analytics


#### UI-185 Analytics Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Analytics Dashboard, Snowflake and Analytics |
| User role | Data Analyst and Executive |
| Purpose | Give leaders headline claims, underwriting, customer, fraud and AI metrics with definitions. |
| Entry point | Analytics dashboard, scheduled report link or data catalog. |
| Navigation | Global header with organisation identity, primary navigation for the Snowflake and Analytics area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | KPI cards with definitions; Trend charts; Data freshness badge; Drill down links. |
| Data required | Curated metrics; Definitions; Freshness. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-089 API-090 in the Analytics domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Analyst and Executive with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Drill into domain; View metric definition. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-093 REQ-094 REQ-095 |
| Related workflow | WF-025 |


#### UI-186 Claims Analytics

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Claims Analytics, Snowflake and Analytics |
| User role | Data Analyst and Executive |
| Purpose | Analyse claim volumes, cycle time, settlement, reopen and customer outcome metrics. |
| Entry point | Analytics dashboard, scheduled report link or data catalog. |
| Navigation | Global header with organisation identity, primary navigation for the Snowflake and Analytics area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Volume and cycle time charts; Settlement distribution; Reopen rate; Segment filters. |
| Data required | Claims metrics; Segments. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-090 API-091 in the Analytics domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Analyst and Executive with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Filter segment; Export approved report; View definition. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-095 REQ-096 REQ-097 |
| Related workflow | WF-025 |


#### UI-187 Underwriting Analytics

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Underwriting Analytics, Snowflake and Analytics |
| User role | Data Analyst and Executive |
| Purpose | Analyse application funnel, decision mix, referral reasons and loss ratio indicators. |
| Entry point | Analytics dashboard, scheduled report link or data catalog. |
| Navigation | Global header with organisation identity, primary navigation for the Snowflake and Analytics area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Funnel chart; Decision mix; Referral reason table; Risk segment view. |
| Data required | Underwriting metrics; Segments. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-091 API-088 in the Analytics domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Analyst and Executive with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Filter product; View referral reasons. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-097 REQ-098 REQ-099 |
| Related workflow | WF-025 |


#### UI-188 Customer Analytics

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Customer Analytics, Snowflake and Analytics |
| User role | Data Analyst and Executive |
| Purpose | Analyse customer retention, contact reasons, digital adoption and satisfaction signals. |
| Entry point | Analytics dashboard, scheduled report link or data catalog. |
| Navigation | Global header with organisation identity, primary navigation for the Snowflake and Analytics area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Retention chart; Contact reason table; Digital adoption; Satisfaction summary. |
| Data required | Customer metrics; Contact reasons. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-088 API-089 in the Analytics domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Analyst and Executive with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Filter cohort; View contact reasons. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-099 REQ-100 REQ-101 |
| Related workflow | WF-025 |


#### UI-189 Fraud Analytics

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Fraud Analytics, Snowflake and Analytics |
| User role | Data Analyst and Executive |
| Purpose | Analyse alert outcomes, confirmed fraud rate, false positive burden and recovery. |
| Entry point | Analytics dashboard, scheduled report link or data catalog. |
| Navigation | Global header with organisation identity, primary navigation for the Snowflake and Analytics area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Outcome funnel; False positive chart; Recovery summary; Signal performance table. |
| Data required | Fraud metrics; Signals; Outcomes. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-089 API-090 in the Analytics domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Analyst and Executive with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | View signal performance; Filter period. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Fraud content uses probabilistic language with reasons, access is purpose logged, entity linking shows source and strength, and adverse outcomes require manager approval and customer impact assessment. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-101 REQ-102 REQ-093 |
| Related workflow | WF-025 |


#### UI-190 AI Analytics

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | AI Analytics, Snowflake and Analytics |
| User role | Data Analyst and Executive |
| Purpose | Analyse AI adoption, override rates, quality, cost per outcome and incident trends. |
| Entry point | Analytics dashboard, scheduled report link or data catalog. |
| Navigation | Global header with organisation identity, primary navigation for the Snowflake and Analytics area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Adoption chart; Override rate; Quality trend; Cost per outcome; Incident trend. |
| Data required | AI metrics; Costs; Incidents. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-090 API-091 in the Analytics domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Analyst and Executive with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Drill into system; View overrides. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-093 REQ-094 REQ-095 |
| Related workflow | WF-025 |


#### UI-191 Snowflake Data Explorer

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Snowflake Data Explorer, Snowflake and Analytics |
| User role | Data Analyst and Executive |
| Purpose | Query governed Snowflake datasets through approved views with masking and cost controls. |
| Entry point | Analytics dashboard, scheduled report link or data catalog. |
| Navigation | Global header with organisation identity, primary navigation for the Snowflake and Analytics area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Dataset selector; Query builder; Results grid with masked columns; Query cost estimate. |
| Data required | Approved views; Columns; Masking policy. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-091 API-088 in the Analytics domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Analyst and Executive with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Run query; Save query; Export approved result. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-095 REQ-096 REQ-097 |
| Related workflow | WF-025 |


#### UI-192 Analytical Dataset

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Analytical Dataset, Snowflake and Analytics |
| User role | Data Analyst and Executive |
| Purpose | Show one analytical dataset definition, grain, measures, dimensions and refresh. |
| Entry point | Analytics dashboard, scheduled report link or data catalog. |
| Navigation | Global header with organisation identity, primary navigation for the Snowflake and Analytics area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Definition panel; Grain and keys; Measure list; Dimension list; Refresh status. |
| Data required | Dataset definition; Measures; Refresh. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-088 API-089 in the Analytics domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Analyst and Executive with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | View lineage; Request change. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-097 REQ-098 REQ-099 |
| Related workflow | WF-025 |


#### UI-193 Report Builder

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Report Builder, Snowflake and Analytics |
| User role | Data Analyst and Executive |
| Purpose | Build governed reports from approved datasets with filters, charts and sharing controls. |
| Entry point | Analytics dashboard, scheduled report link or data catalog. |
| Navigation | Global header with organisation identity, primary navigation for the Snowflake and Analytics area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Dataset picker; Field selector; Filter builder; Chart preview; Sharing panel. |
| Data required | Approved datasets; Fields; Sharing policy. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-089 API-090 in the Analytics domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Analyst and Executive with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. |
| Actions | Build report; Preview; Save report; Share with approval. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-099 REQ-100 REQ-101 |
| Related workflow | WF-025 |


#### UI-194 Scheduled Reports

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Scheduled Reports, Snowflake and Analytics |
| User role | Data Analyst and Executive |
| Purpose | Manage report schedules, recipients, delivery failures and sign off. |
| Entry point | Analytics dashboard, scheduled report link or data catalog. |
| Navigation | Global header with organisation identity, primary navigation for the Snowflake and Analytics area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Schedule table; Recipient list; Delivery status; Failure alerts. |
| Data required | Schedules; Recipients; Deliveries. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-090 API-091 in the Analytics domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role Data Analyst and Executive with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Create schedule; Pause schedule; Resend report. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-101 REQ-102 REQ-093 |
| Related workflow | WF-025 |


### Administration


#### UI-195 Admin Dashboard

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Admin Dashboard, Administration |
| User role | System Administrator |
| Purpose | Show user, role, integration and configuration health for administrators. |
| Entry point | Admin dashboard or access request notification, administrator role required. |
| Navigation | Global header with organisation identity, primary navigation for the Administration area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | User and role summary; Pending access requests; Integration health; Configuration change alerts. |
| Data required | Users; Roles; Integrations; Changes. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-092 API-093 in the Administration domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role System Administrator with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load. |
| Actions | Open access requests; View integrations. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Filters validate date ranges and combinations, search terms are length limited and encoded, exports validate scope and approval, and large result sets paginate server side. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Privileged changes require dual control and change reason, policy changes are simulated before activation, secret values are never displayed, and toxic permission combinations are blocked. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-106 REQ-107 REQ-108 |
| Related workflow | WF-024 |


#### UI-196 Users

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Users, Administration |
| User role | System Administrator |
| Purpose | Manage staff and customer accounts lifecycle with status and last activity. |
| Entry point | Admin dashboard or access request notification, administrator role required. |
| Navigation | Global header with organisation identity, primary navigation for the Administration area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | User table; Status filters; Department filter; Invite staff control. |
| Data required | User accounts; Departments; Status. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-093 API-094 in the Administration domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role System Administrator with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Invite user; Open user; Disable user with approval. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Privileged changes require dual control and change reason, policy changes are simulated before activation, secret values are never displayed, and toxic permission combinations are blocked. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-108 REQ-109 REQ-110 |
| Related workflow | WF-024 |


#### UI-197 User Detail

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | User Detail, Administration |
| User role | System Administrator |
| Purpose | Show one user roles, permissions, sessions, activity and access reviews. |
| Entry point | Admin dashboard or access request notification, administrator role required. |
| Navigation | Global header with organisation identity, primary navigation for the Administration area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Profile summary; Role assignments; Effective permissions; Sessions; Activity link; Access review status. |
| Data required | User record; Roles; Permissions; Sessions. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-094 API-095 in the Administration domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role System Administrator with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Assign role with approval; Revoke sessions; Start access review. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, retrieved content is treated as data not instruction, prompt injection and DLP checks run before display, and no consequential action can be taken from AI output without named human approval. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-110 REQ-111 REQ-103 |
| Related workflow | WF-024 |


#### UI-198 Roles

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Roles, Administration |
| User role | System Administrator |
| Purpose | Manage role definitions, membership counts and permission summaries. |
| Entry point | Admin dashboard or access request notification, administrator role required. |
| Navigation | Global header with organisation identity, primary navigation for the Administration area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Role table; Member counts; Permission summary; System role badges. |
| Data required | Roles; Memberships. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-095 API-096 in the Administration domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role System Administrator with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Create role; Open role; Clone role. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Privileged changes require dual control and change reason, policy changes are simulated before activation, secret values are never displayed, and toxic permission combinations are blocked. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-103 REQ-104 REQ-105 |
| Related workflow | WF-024 |


#### UI-199 Permissions

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Permissions, Administration |
| User role | System Administrator |
| Purpose | Browse the permission catalogue by resource, action and risk level. |
| Entry point | Admin dashboard or access request notification, administrator role required. |
| Navigation | Global header with organisation identity, primary navigation for the Administration area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Permission table; Resource filters; Risk badges; Roles using permission. |
| Data required | Permissions; Resources; Roles. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-096 API-092 in the Administration domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role System Administrator with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Filter permissions; View role usage. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Privileged changes require dual control and change reason, policy changes are simulated before activation, secret values are never displayed, and toxic permission combinations are blocked. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-105 REQ-106 REQ-107 |
| Related workflow | WF-024 |


#### UI-200 Access Policies

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Access Policies, Administration |
| User role | System Administrator |
| Purpose | Manage RBAC and ABAC policies with conditions, scope and simulation. |
| Entry point | Admin dashboard or access request notification, administrator role required. |
| Navigation | Global header with organisation identity, primary navigation for the Administration area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Policy table; Condition editor view; Simulation panel; Version history. |
| Data required | Access policies; Conditions; Versions. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-092 API-093 in the Administration domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role System Administrator with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Simulate policy; Propose policy change; View history. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Privileged changes require dual control and change reason, policy changes are simulated before activation, secret values are never displayed, and toxic permission combinations are blocked. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-107 REQ-108 REQ-109 |
| Related workflow | WF-024 |


#### UI-201 Departments

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Departments, Administration |
| User role | System Administrator |
| Purpose | Manage departments, managers, cost centres and default access profiles. |
| Entry point | Admin dashboard or access request notification, administrator role required. |
| Navigation | Global header with organisation identity, primary navigation for the Administration area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Department table; Manager column; Member counts; Default profile summary. |
| Data required | Departments; Managers; Profiles. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-093 API-094 in the Administration domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role System Administrator with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Create department; Edit department. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-109 REQ-110 REQ-111 |
| Related workflow | WF-024 |


#### UI-202 System Configuration

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | System Configuration, Administration |
| User role | System Administrator |
| Purpose | Manage non secret system settings with change control and audit. |
| Entry point | Admin dashboard or access request notification, administrator role required. |
| Navigation | Global header with organisation identity, primary navigation for the Administration area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Setting groups; Current values; Change request panel; Audit link. |
| Data required | Configuration settings; Change requests. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-094 API-095 in the Administration domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role System Administrator with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. |
| Actions | Propose change; View change history. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Privileged changes require dual control and change reason, policy changes are simulated before activation, secret values are never displayed, and toxic permission combinations are blocked. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-111 REQ-103 REQ-104 |
| Related workflow | WF-024 |


#### UI-203 Integrations

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Integrations, Administration |
| User role | System Administrator |
| Purpose | Manage external integrations, health, credentials reference and data flows. |
| Entry point | Admin dashboard or access request notification, administrator role required. |
| Navigation | Global header with organisation identity, primary navigation for the Administration area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Integration table; Health badges; Data flow summary; Credential reference status without secret values. |
| Data required | Integrations; Health; Flows. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-095 API-096 in the Administration domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role System Administrator with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Test connection; Pause integration; View data flow. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-104 REQ-105 REQ-106 |
| Related workflow | WF-024 |


#### UI-204 API Keys

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | API Keys, Administration |
| User role | System Administrator |
| Purpose | Manage API keys for approved integrations with scope, expiry and rotation. |
| Entry point | Admin dashboard or access request notification, administrator role required. |
| Navigation | Global header with organisation identity, primary navigation for the Administration area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Key table with masked identifiers; Scope summary; Expiry alerts; Rotation control. |
| Data required | API key metadata; Scopes; Expiry. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-096 API-092 in the Administration domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role System Administrator with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Create key via secure flow; Rotate key; Revoke key. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Privileged changes require dual control and change reason, policy changes are simulated before activation, secret values are never displayed, and toxic permission combinations are blocked. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-106 REQ-107 REQ-108 |
| Related workflow | WF-024 |


#### UI-205 Feature Flags

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Feature Flags, Administration |
| User role | System Administrator |
| Purpose | Manage feature flags with rollout, targeting, kill switch and audit. |
| Entry point | Admin dashboard or access request notification, administrator role required. |
| Navigation | Global header with organisation identity, primary navigation for the Administration area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Flag table; Rollout percentage; Targeting summary; Kill switch control. |
| Data required | Feature flags; Rollouts; Targeting. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-092 API-093 in the Administration domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role System Administrator with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. |
| Actions | Change rollout with approval; Activate kill switch. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Privileged changes require dual control and change reason, policy changes are simulated before activation, secret values are never displayed, and toxic permission combinations are blocked. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-108 REQ-109 REQ-110 |
| Related workflow | WF-024 |


#### UI-206 Notification Configuration

| Field | Detail |
| --- | --- |
| Ticket ID and screen name | Notification Configuration, Administration |
| User role | System Administrator |
| Purpose | Configure notification templates, channels, quiet hours and escalation rules. |
| Entry point | Admin dashboard or access request notification, administrator role required. |
| Navigation | Global header with organisation identity, primary navigation for the Administration area, breadcrumb trail, account menu, help route and sign out. Record screens keep the record reference, status badge and key actions visible in a sticky header on scroll. Back navigation returns to the originating list with filters and scroll position preserved. |
| Components | Template list; Channel settings; Quiet hours; Escalation rules; Test send panel. |
| Data required | Templates; Channels; Rules. Data classification and masking apply by field, stale data shows a freshness badge. |
| API dependencies | API-093 API-094 in the Administration domain, plus identity and audit services. Contracts are specified in the API and event contracts document. |
| Permissions | Role System Administrator with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited. |
| States | Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology. Empty: plain language explanation of why nothing is shown and the next action available. Error: recoverable error message with retry, reference code for support and no sensitive detail. Permission denied: explains the role cannot access this area, offers access request route, event audited. Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login. Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused. |
| Actions | Edit template; Test notification; Publish template with approval. Consequential actions require confirmation with summary of effect, and approval where authority rules state it. |
| Validation | Inputs validate type, length, range and allowed values server side. State transitions validate against the relevant state machine guards and authority limits before any change is saved. |
| Errors | Errors use plain language, state what happened, what was not saved, and what to do next. System errors show a support reference without stack traces or sensitive data. Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe. |
| Security considerations | Authentication and authorisation checked server side on every request, object level scope enforced, sensitive fields masked by default, all views of customer data and all actions audit logged, output encoded against cross site scripting, forms protected against cross site request forgery. Privileged changes require dual control and change reason, policy changes are simulated before activation, secret values are never displayed, and toxic permission combinations are blocked. |
| Accessibility | WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables. |
| Responsive behaviour | Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions. |
| Related requirements | REQ-110 REQ-111 REQ-103 |
| Related workflow | WF-024 |


## UI design system

The design system is a build deliverable with tokens, components and usage rules. Values in this section are proposed starting points for design and accessibility testing, not claims about a finished product.


### Typography and spacing

- Type scale: display 32, heading 24, 20 and 16, body 16 for customer surfaces and 14 for dense staff workspaces, caption 12. Line height 1.5 for body text.
- Spacing scale in 4 point steps: 4, 8, 12, 16, 24, 32, 48. Page gutters 16 on mobile, 24 on tablet, 32 on desktop. Maximum content width for reading pages, full width for workspaces.
- Customer language is plain English at reading age guidance set by compliance, insurance terms explained at first use, numbers and dates formatted for locale.


### Colour and status

- Colour tokens for background, surface, text, muted text, border, primary action, success, warning, danger and information, each pair tested for contrast in light mode first, dark mode as a later enhancement.
- Status is never colour alone: every badge carries text, every chart series carries a label, every alert carries an icon with text equivalent.
- AI generated content uses a consistent labelled container with citation links, distinct from human authored content without relying on colour alone.


### Buttons, forms and inputs

- Button hierarchy: primary for the single main action, secondary for alternatives, tertiary for low emphasis, danger for destructive actions with confirmation. Disabled state explains why on hover and focus where the reason is not obvious.
- Forms: labels always visible, hint text before input, error text after input linked by described by, required marked in text, autocomplete attributes for identity fields, currency and date inputs with format guidance.
- Approval controls: approve, approve with conditions, request changes and reject are distinct actions with rationale capture, authority display and separation of duties messaging.


### Tables, cards, badges, alerts, modals and drawers

- Tables: sticky header, sortable columns announced, row actions in a consistent menu, bulk actions with selection count and confirmation, pagination with total count and page size choice.
- Cards: summary cards show title, key value, status badge, freshness and drill down link. Claim and policy cards show next action and owner.
- Badges: status, priority, risk tier, classification and AI generated badges with text labels and consistent vocabulary across modules.
- Alerts: inline for field and panel issues, banner for page level service notices, toast only for non critical confirmations with persistent record in notifications.
- Modals for confirmation and short focused tasks only, focus trapped and returned, escape closes where safe. Drawers for record detail, entity detail and span detail without losing list context.


### Navigation, breadcrumbs, pagination, search and filters

- Primary navigation by area with role based visibility, breadcrumb trail on record screens, tabs for record sections with counts where useful.
- Search with scoped suggestions, recent searches for staff, masked results before identity verification, and no existence leak for records outside scope.
- Filters as removable chips with clear all, saved views for queues, filter state in the URL for staff workspaces so links can be shared within scope.
- Pagination server side with stable ordering, cursor pagination for audit and trace explorers.


### Charts, timelines and data display

- Charts show title, definition link, period, freshness, axis labels, data table alternative and annotation for known events such as model version changes.
- Timelines show actor, source (customer, staff, system or AI assisted), timestamp, outcome and link to audit or AI run where authorised.
- Confidence indicators use plain language bands with explanation, never a bare percentage without meaning. Fraud scores show band, reasons and uncertainty wording.


### AI components, evidence citations and approval controls

- AI summary component: labelled container, cited statements with source links to document page anchors, uncertainty and gaps list, model and prompt version available to authorised staff, accept, edit, reject and feedback controls.
- Evidence citation component: source document name, page or section anchor, extract preview, relevance tag and integrity status.
- Draft component: AI draft shown in editable field with template version, placeholder highlighting that blocks send, and human approver recorded on send.
- Approval component: decision summary, evidence pack links, authority check result, conditions field, rationale field and audit reference after decision.
- Agent run component: step timeline, tool call cards with policy decision, token and cost summary, human approval points and cancel control.

