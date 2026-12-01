# Requirements Discovery Log: CR-2026-0147

**Last updated:** 2026-12-01

## Summary

> The categories below are owned by the requirements-elaboration workflow for organizing discovery. They are not client-defined policy or classification.

| ID | Round | Question (short) | Category | Blocking | Status | Intended respondent | Upstream update recorded? |
|---|---|---|---|---|---|---|---|
| RD-01 | 1 | Which replacement scenarios are in scope? | Discovery question | Blocking | Answered | Accountable business/product owner (Maya Shah) | Not applicable (renewal exclusion recorded through RD-04) |
| RD-02 | 1 | What makes a request eligible for digital replacement? | Discovery question | Blocking | Answered (detail open in RD-11) | Accountable business/product owner (Maya Shah) | Not applicable |
| RD-03 | 1 | What must happen when a customer cannot complete a request digitally? | Discovery question | Blocking | Answered (detail open in RD-13) | Accountable business/product owner (Maya Shah) | Not applicable |
| RD-04 | 1 | Are there exclusions beyond new-card applications and credit cards? | Discovery question | Blocking | Answered | Accountable business/product owner (Maya Shah) | Yes |
| RD-05 | 1 | Business rationale missing from the intake record | Upstream correction | Non-blocking (intake record maintenance) | Answered | Accountable business/product owner (Maya Shah) | Yes |
| RD-06 | 1 | Are any material constraints already known? | Discovery question | Potentially blocking | Answered (upstream question in RD-14) | Accountable business/product owner (Maya Shah) | See RD-14 |
| RD-07 | 1 | Who holds the SME and BA roles for this change? | Discovery question | Potentially blocking | Answered (SME naming open in RD-12) | Delivery Lead coordination; Everyday Banking Product for the SME | Yes |
| RD-08 | 1 | Additional impacted capabilities, systems and dependencies | Discovery question | Non-blocking (carried to solution assessment) | Open | Technology Representatives (not yet assigned; architecture representatives to be confirmed when solution assessment begins; Daniel Mercer coordinates) | Not applicable |
| RD-09 | 1 | Control implications | Discovery question | Non-blocking (carried to control assessment) | Open | Relevant control functions (control representatives to be confirmed when control assessment begins; Daniel Mercer coordinates) | Not applicable |
| RD-10 | 2 | How does required behaviour differ between damaged, lost and stolen cards? | Discovery question | Blocking | Answered | Accountable business/product owner (Maya Shah) | Not applicable (see RD-16) |
| RD-11 | 2 | What does "active card eligible for replacement" mean in existing servicing rules? | Discovery question | Blocking | Answered | Debit-card servicing SME (Sofia Bennett); Maya Shah for the resulting decision | Not applicable |
| RD-12 | 2 | Who is the debit-card servicing SME for this change? | Discovery question | Blocking | Answered | Everyday Banking Product | Yes |
| RD-13 | 2 | Which reasons for not completing digitally need a different message or assisted channel? | Discovery question | Potentially blocking (resolved round 3) *Superseded 2026-12-01 (cause IR-001-F01): "Potentially blocking (deciding role not recorded)"* | Answered (round 3; detail continues in RD-15) | Accountable business/product owner (Maya Shah) | Not applicable |
| RD-14 | 2 | Should the intake record's constraints field reflect the RD-06 constraints? | Upstream correction | Non-blocking (upstream artifact maintenance; client position) | Answered | Client Delivery Lead (authorized) | Yes |
| RD-15 | 3 | Exact assisted channel, wording and presentation when a request cannot be completed digitally | Discovery question | Non-blocking (carried to later UX elaboration / appropriate later activity) | Open | Accountable business/product owner (Maya Shah); UX (not yet established); servicing input from Sofia Bennett within her authority; Daniel Mercer coordinates | Not applicable |
| RD-16 | 3 | Intake record "Out of scope" and "Open items" after round-2 decisions | Upstream correction | Non-blocking (upstream artifact maintenance; client position) | Answered | Maya Shah for the content; Client Delivery Lead authorized earlier intake updates | Yes |
| RD-17 | 3 | Must the customer provide or confirm anything beyond card and reason, and must the confirmation present anything beyond successful submission? | Discovery question | Potentially blocking | Answered (next-step content continues in RD-18) | Accountable business/product owner (Maya Shah) | Yes (address-change exclusion) |
| RD-18 | 4 | Which business-level next steps, if any, must the confirmation tell the customer while awaiting replacement? | Discovery question | Potentially blocking | Answered (later-identified next steps continue in RD-20) | Accountable business/product owner (Maya Shah) | Not applicable |
| RD-19 | 4 | Who owns resolution of RD-08 and of the RD-15 channel input, or may ownership be assigned when those activities begin? | Discovery question | Potentially blocking | Answered | Delivery Lead (Daniel Mercer) | Yes (subsequent-activity participation) |
| RD-20 | 5 | Business-level next steps for the confirmation identified through later servicing or UX work | Discovery question | Non-blocking (carried to later servicing or UX work) | Open | Accountable business/product owner (Maya Shah); servicing input from Sofia Bennett within her authority; UX (not yet established); Daniel Mercer coordinates | Not applicable |
| RD-21 | 5 | Does Maya Shah accept the elaborated requirements as sufficient for solution assessment to begin? | Business acceptance | Blocking (for Accepted for solution assessment) | Open | Accountable business/product owner (Maya Shah) | Not applicable |

Round 1 responses are recorded in [discovery-responses-round-1.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md). Round 2 responses, and the RD-05 response, are recorded in [discovery-responses-round-2.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md). Round 3 responses, including the RD-13 decision authority, are recorded in [discovery-responses-round-3.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md). Round 4 responses (RD-18, RD-19) are recorded in [discovery-responses-round-4.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md). Round 5: RD-21 (business acceptance) is for Maya Shah. When to present it, relative to the independent requirements review the Client Delivery Lead expects next, is for the user to decide. RD-20 is carried to later servicing or UX work and is not being asked now. RD-08, RD-09 and RD-15 stay explicit for later activities and are not being asked now.

*Superseded 2026-12-01:* "For client response now (round 4): RD-18 and RD-19. RD-08, RD-09 and RD-15 stay explicit for later activities and are not being asked now."

*Superseded 2026-11-30:* "For client response now (round 3): RD-13 (who made the returned decisions), RD-16 and RD-17."

## RD-01: Supported replacement scenarios

- **Question:** Which debit-card replacement scenarios is the digital capability intended to support?
- **Why raised:** The intake lists "supported replacement scenarios" as not yet defined. The client names it as a starting point for discovery. The scenarios decide which stories exist and what each one must do.
- **Category:** Discovery question
- **Evidence / source:** [intake-record.md — Open items, High-level scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); [client-clarifications.md — Starting points for discovery](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md). Domain observation, not established client fact: replacement can arise in different situations (for example a damaged, lost or stolen card), and these may need different servicing. These examples only illustrate the question. They are not exhaustive and do not suggest that any of them is in scope.
- **Intended respondent / decision authority:** Accountable business/product owner, Maya Shah ([discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md)). Under the [Requirements Discovery Guidance](../../../enterprise-inputs/guidance/requirements-discovery-guidance.md) this role establishes or approves scope.
- **Blocking:** Blocking. Under the [Requirements Readiness Standard](../../../enterprise-inputs/standards/requirements-readiness-standard.md), feature scope must be defined well enough for solution assessment, and there must be no unresolved scope decision that would stop the architecture team understanding what it is assessing.
- **Round:** 1
- **Status:** Answered
- **Raised:** 2026-11-30
- **Client response:** Established: the initial digital scope includes "damaged cards where the customer still has the card", "lost cards" and "stolen cards". Established: "Routine card expiry/renewal is excluded. It remains handled by the existing renewal process." Open: "Do not assume that the damaged, lost and stolen scenarios have identical business behaviour. Their behaviour remains to be elaborated."
- **Response source:** [discovery-responses-round-1.md — RD-01](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md#rd-01-supported-replacement-scenarios). Decided by Maya Shah, accountable business/product owner; returned by the Client Delivery Lead; recorded 2026-11-30.
- **Authority check:** Has authority. Under the Requirements Discovery Guidance, the accountable business/product owner establishes or approves scope, and Maya Shah holds that role for this change ([owner-confirmation.md](../../../enterprise-inputs/changes/CR-2026-0147/owner-confirmation.md)).
- **Resulting business decision:** Supported scenarios are a damaged card the customer still has, a lost card, and a stolen card. Routine expiry/renewal is out of scope. Scenario-specific behaviour is not yet established and must not be assumed to be identical.
- **Affected artifacts:** feature.md: Scope, Out of scope, High-level functional requirements (FB-01), Business rules (BR-01), Feature acceptance conditions; F01-S01 (statement, description, F01-S01-AC2); readiness criteria "Feature scope and material exclusions", "Significant customer/user behaviours"
- **Recommended upstream update:** None separately. The renewal exclusion is now in the intake record's "Out of scope" field (see RD-04). The intake "High-level scope" ("appropriate replacement requests for existing debit cards") stays consistent with the decision.
- **Upstream update recorded:** Not applicable
- **Follow-up / next question:** RD-10 (scenario-specific behaviour).

## RD-02: Eligibility

- **Question:** What conditions must a customer and a debit card meet for a replacement request to be made through digital banking?
- **Why raised:** The intake refers to "eligible" replacement requests and "appropriate replacement requests" but lists eligibility as not yet defined. The client names it as a starting point. Without it, the business rules and the eligibility boundaries in the acceptance criteria cannot be stated.
- **Category:** Discovery question
- **Evidence / source:** [intake-record.md — Expected outcome, High-level scope, Open items](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); [client-clarifications.md — Starting points for discovery](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md)
- **Intended respondent / decision authority:** Accountable business/product owner, Maya Shah. This role makes business-rule decisions ([Requirements Discovery Guidance](../../../enterprise-inputs/guidance/requirements-discovery-guidance.md)). SMEs could supply operational information, but none was established for this change when the question was raised (see RD-07).
- **Blocking:** Blocking. The Requirements Readiness Standard requires that applicable business rules have been identified and documented.
- **Round:** 1
- **Status:** Answered. The detailed meaning of "eligible for replacement" continues in RD-11.
- **Raised:** 2026-11-30
- **Client response:** Established: "The customer must be an existing personal-banking customer using authenticated digital banking." "The debit card must belong to that customer, and must be an active card eligible for replacement." "The request must concern one of the supported scenarios under RD-01." Open: "The detailed meaning of 'eligible for replacement' is unresolved. The appropriate debit-card servicing SME must confirm the existing card-status or servicing rules."
- **Response source:** [discovery-responses-round-1.md — RD-02](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md#rd-02-eligibility). Decided by Maya Shah, accountable business/product owner; returned by the Client Delivery Lead; recorded 2026-11-30.
- **Authority check:** Has authority. The accountable business/product owner makes business-rule decisions (Requirements Discovery Guidance). The open detail is directed by the client to the debit-card servicing SME, which matches the guidance that SMEs give authoritative operational information.
- **Resulting business decision:** Eligibility needs all of the following: an existing personal-banking customer using authenticated digital banking; a debit card belonging to that customer; an active card eligible for replacement; and a supported scenario (RD-01). What "eligible for replacement" means in detail is unresolved.
- **Affected artifacts:** feature.md: Customer/user groups, Business rules (BR-02), Feature acceptance conditions; F01-S01 (F01-S01-AC1, F01-S01-AC3, unresolved acceptance area); readiness criteria "Applicable business rules", "Intended customer/user populations"
- **Recommended upstream update:** None
- **Upstream update recorded:** Not applicable
- **Follow-up / next question:** RD-11 (detailed eligibility rules), which depends on RD-12 (naming the SME).

## RD-03: When a request cannot be completed digitally

- **Question:** When a customer cannot complete a replacement request digitally (for example because the request is not eligible or the scenario is not supported), what must the customer experience?
- **Why raised:** Exception handling is not yet defined in the intake, and the client names it as a starting point. The expected outcome is that more customers can complete requests "without requiring assisted servicing". That leaves open what happens to customers who cannot.
- **Category:** Discovery question
- **Evidence / source:** [intake-record.md — Expected outcome, Open items](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); [client-clarifications.md — Starting points for discovery](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md)
- **Intended respondent / decision authority:** Accountable business/product owner, Maya Shah
- **Blocking:** Blocking. The Requirements Readiness Standard requires that important alternative and exception behaviours known from business discovery are represented.
- **Round:** 1
- **Status:** Answered. The message and channel detail continues in RD-13.
- **Raised:** 2026-11-30
- **Client response:** Established: when the request cannot be completed digitally, "the customer is told that the request could not be completed digitally"; "the customer is directed to an appropriate assisted-servicing channel"; "internal processing or technical failure information is not exposed." Open: "No single message or assisted channel is established yet. Both may depend on why the request cannot proceed."
- **Response source:** [discovery-responses-round-1.md — RD-03](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md#rd-03-when-a-request-cannot-be-completed-digitally). Decided by Maya Shah, accountable business/product owner; returned by the Client Delivery Lead; recorded 2026-11-30.
- **Authority check:** Has authority. This is a business-rule and required-behaviour decision by the accountable business/product owner.
- **Resulting business decision:** When a request cannot be completed digitally, the customer is told so and directed to an appropriate assisted-servicing channel, and no internal processing or technical failure information is exposed. The message and channel for each reason are not yet established.
- **Affected artifacts:** feature.md: High-level functional requirements (FB-03), Business rules (BR-03), Feature acceptance conditions (FAC-2); F01-S01 (Error/exception behaviour, F01-S01-AC4, unresolved acceptance area); readiness criterion "Important alternative and exception behaviours"
- **Recommended upstream update:** None
- **Upstream update recorded:** Not applicable
- **Follow-up / next question:** RD-13 (message and channel for each reason). Failure after submission was anticipated in round 1. It is now covered by the general rule in BR-03, and no separate question is raised.

## RD-04: Further exclusions

- **Question:** Beyond new-card applications and credit-card replacement, are any other exclusions established for this capability?
- **Why raised:** The intake states "Other exclusions have not yet been determined" (intake review UR-6). The readiness standard asks for material exclusions to be defined.
- **Category:** Discovery question
- **Evidence / source:** [intake-record.md — Out of scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md) (superseded wording, as recorded at the time the question was raised)
- **Intended respondent / decision authority:** Accountable business/product owner, Maya Shah. This role establishes or approves scope.
- **Blocking:** Blocking. The Requirements Readiness Standard requires feature scope and material exclusions defined sufficiently for solution assessment.
- **Round:** 1
- **Status:** Answered
- **Raised:** 2026-11-30
- **Client response:** Established: the exclusions are new-card applications (remains), credit-card replacement (remains), routine card expiry/renewal (added) and business-banking debit cards (added). Upstream authorization: "The Client Delivery Lead explicitly authorized updating the intake record so that these refined exclusions are reflected upstream. Applied to intake-record.md on 2026-11-30."
- **Response source:** [discovery-responses-round-1.md — RD-04](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md#rd-04-additional-exclusions). Decided by Maya Shah, accountable business/product owner; returned by the Client Delivery Lead; recorded 2026-11-30.
- **Authority check:** Has authority. The accountable business/product owner establishes scope. The upstream update was authorized by the Client Delivery Lead.
- **Resulting business decision:** Four exclusions: new-card applications; credit-card replacement; routine card expiry/renewal; business-banking debit cards.
- **Affected artifacts:** feature.md: Out of scope, Customer/user groups; readiness criteria "Feature scope and material exclusions", "Material scope changes from intake have been captured back"
- **Recommended upstream update:** Update the intake record's "Out of scope" field with the refined exclusions.
- **Upstream update recorded:** Yes ([intake-record.md — Out of scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md), updated 2026-11-30, with the earlier wording marked superseded)
- **Follow-up / next question:** None

## RD-05: Business rationale missing from the intake record

- **Question:** What is the business rationale for this change, so that it can be recorded in the intake record?
- **Why raised:** The intake record has no "Business rationale" field, although the [Change / Request Record Standard](../../../enterprise-inputs/templates/change-request-template.md) requires one. This was carried forward from intake review (SF-1, Q2). Under the [Delivery Principles](../../../enterprise-inputs/guidance/delivery-principles.md) the upstream artifact should normally be corrected, rather than downstream artifacts standing in for it.
- **Category:** Upstream correction
- **Evidence / source:** [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md) (no rationale field); [change-request-template.md — Business rationale](../../../enterprise-inputs/templates/change-request-template.md). Delivery context, not client evidence: [intake-readiness-assessment.md SF-1, Q2](../intake-readiness-assessment.md)
- **Intended respondent / decision authority:** Maya Shah, accountable business/product owner, has authority to provide and confirm the rationale. Elena Park (Business Analyst) may document it, but Maya Shah must confirm it before the intake record is corrected ([client-clarifications.md — Business rationale for the intake record](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#business-rationale-for-the-intake-record)). *Superseded 2026-11-30:* "The accountable business/product owner (Maya Shah) or the Requestor (Digital Banking Product) supplies the rationale. Client guidance does not say who authorizes the update to the intake record." Replaced by the client clarification above.
- **Blocking:** Non-blocking (intake record maintenance). The feature's business context uses the recorded problem and outcome. The missing rationale does not stop requirements from being elaborated.
- **Round:** 1
- **Status:** Answered
- **Raised:** 2026-11-30
- **Client response:** Round 2: "Debit-card replacement is a routine servicing need for which some customers currently require assisted service. Providing digital self-service for eligible replacement scenarios is intended to improve customer convenience and reduce avoidable assisted-servicing demand while retaining assisted service for situations that cannot appropriately be completed digitally." Maya Shah authorized this wording for the intake record. *Superseded 2026-11-30 (round 1):* "No rationale supplied. The client recorded: 'Open: The rationale has not yet been supplied, so the intake record has not been corrected.'"
- **Response source:** [discovery-responses-round-2.md — RD-05](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-05-business-rationale). Confirmed and approved by Maya Shah, accountable business/product owner; returned by the Client Delivery Lead; recorded 2026-11-30. Also [client-clarifications.md — Business rationale for the intake record](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#business-rationale-for-the-intake-record) (marked Resolved).
- **Authority check:** Has authority. The client clarification gives Maya Shah authority to provide and confirm the rationale.
- **Resulting business decision:** The rationale above is the business rationale for CR-2026-0147.
- **Affected artifacts:** feature.md: Business context / problem; readiness criterion "business objective remains clear and consistent"
- **Recommended upstream update:** Add the "Business rationale" field to [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md) with the rationale as confirmed by Maya Shah.
- **Upstream update recorded:** Yes ([intake-record.md — Business rationale](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md), added 2026-11-30)
- **Follow-up / next question:** None

## RD-06: Known constraints

- **Question:** Are any material constraints (for example policy, regulatory or operational) already known that the debit-card replacement capability must respect?
- **Why raised:** The intake records known assumptions and constraints as "To be validated during requirements elaboration" (intake review UR-9, Q4). A known constraint could limit the required behaviour.
- **Category:** Discovery question
- **Evidence / source:** [intake-record.md — Known assumptions / constraints](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md). The example types only explain the question. They are not exhaustive and do not imply that any such constraint exists.
- **Intended respondent / decision authority:** Accountable business/product owner, Maya Shah
- **Blocking:** Potentially blocking. If a business or organizational constraint exists, it would shape the required behaviour. Whether one exists is not known.
- **Round:** 1
- **Status:** Answered
- **Raised:** 2026-11-30
- **Client response:** Established: "The capability must operate within the bank's existing debit-card products and servicing model. This change does not introduce a new debit-card product or redefine the underlying product." "Human-assisted servicing must remain available when replacement cannot be completed digitally." The client instructed "that no speculative regulatory, security, fraud or technical constraints be added." Note: "No upstream update of the intake record's 'Known assumptions / constraints' field was authorized with this response."
- **Response source:** [discovery-responses-round-1.md — RD-06](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md#rd-06-known-constraints). Decided by Maya Shah, accountable business/product owner; returned by the Client Delivery Lead; recorded 2026-11-30.
- **Authority check:** Has authority. These are scope and business-policy constraints decided by the accountable business/product owner.
- **Resulting business decision:** Two constraints. (1) The capability operates within the existing debit-card products and servicing model and introduces no new product or product redefinition. (2) Human-assisted servicing remains available when replacement cannot be completed digitally. No other constraints are established, and none are to be added speculatively.
- **Affected artifacts:** feature.md: Scope (constraint), Out of scope, Business rules (BR-03), Assumptions / open questions; F01-S01 (Error/exception behaviour)
- **Recommended upstream update:** Raised separately as RD-14. Whether to record these constraints in the intake record has not been authorized.
- **Upstream update recorded:** See RD-14
- **Follow-up / next question:** RD-14

## RD-07: Discovery participants not established

- **Question:** Who holds the Subject-Matter Expert and Business Analyst roles for CR-2026-0147?
- **Why raised:** [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md) recorded BA, SMEs, UX and Technology Representatives as "Not yet established". Detailed servicing behaviour and exception handling are starting points for discovery. The [Requirements Discovery Guidance](../../../enterprise-inputs/guidance/requirements-discovery-guidance.md) says SMEs give authoritative information on the existing business process, and the BA normally develops acceptance criteria with participants. UX and Technology Representatives are not asked about yet. The guidance expects them to become involved as the journey and technical questions develop.
- **Category:** Discovery question
- **Evidence / source:** [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md); [requirements-discovery-guidance.md — Roles and decision authority](../../../enterprise-inputs/guidance/requirements-discovery-guidance.md)
- **Intended respondent / decision authority:** When raised: "Client guidance does not say who assigns discovery participants." The response establishes that Daniel Mercer, Delivery Lead, coordinates delivery-team assignments such as the BA, and that Everyday Banking Product is responsible for identifying the debit-card servicing SME.
- **Blocking:** Potentially blocking. The readiness standard does not require these roles. However, it was unclear whether the accountable owner alone could answer the servicing and exception questions with authoritative operational detail. The RD-02 response has since established that an SME is needed for the eligibility detail (see RD-11, RD-12).
- **Round:** 1
- **Status:** Answered. Naming the SME continues in RD-12.
- **Raised:** 2026-11-30
- **Client response:** Established: "Business Analyst: Elena Park, Senior Business Analyst, Digital Banking. Assigned to CR-2026-0147." Daniel Mercer, Delivery Lead, "coordinates delivery-team assignments such as the BA." "Everyday Banking Product is responsible for identifying the appropriate debit-card servicing SME." "A debit-card servicing SME is required." "Maya Shah remains accountable for the resulting business requirements and scope decisions." Open: "No named debit-card servicing SME has been confirmed yet."
- **Response source:** [discovery-responses-round-1.md — RD-07](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md#rd-07-discovery-participation), returned by the Client Delivery Lead with Maya Shah's business decisions, recorded 2026-11-30; [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md), updated 2026-11-30.
- **Authority check:** The client records these assignments in its own participant file, returned by the Client Delivery Lead. They are accepted as client-recorded role assignments. Maya Shah's decision authority is unchanged.
- **Resulting business decision:** None. This is a participant assignment, not a business decision. BA: Elena Park. SME: required, not yet named; Everyday Banking Product is to identify one.
- **Affected artifacts:** requirements-readiness-assessment.md §2.2; RD-05 (respondent); RD-11 (respondent)
- **Recommended upstream update:** Record any assigned participants in [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md).
- **Upstream update recorded:** Yes ([discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md), updated 2026-11-30)
- **Follow-up / next question:** RD-12 (name the SME)

## RD-08: Additional impacted capabilities, systems and dependencies

- **Question:** What capabilities, systems and dependencies, beyond the existing debit-card servicing capability, does this change affect?
- **Why raised:** The intake says additional impacted capabilities or systems "have not yet been assessed" and additional dependencies are "to be identified during analysis" (intake review UR-7, UR-8).
- **Category:** Discovery question
- **Evidence / source:** [intake-record.md — Known affected capability, Known dependencies](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); [client-clarifications.md — Handling of open items](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md)
- **Intended respondent / decision authority:** Technology Representatives (role not yet assigned; [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md) still records "Not yet established"). Round 4 (RD-19): "Architecture and control representatives will be confirmed when those assessments begin", and "Daniel Mercer coordinates subsequent delivery participation" ([discovery-responses-round-4.md — RD-19](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md#rd-19-ownership-of-items-carried-into-later-activities)).
- **Blocking:** Non-blocking (carried to solution assessment). The client states that impacted systems and technical dependencies "may only become fully understood during solution or control assessment and should not be forced to closure during requirements elaboration". The Requirements Readiness Standard allows items that depend on technical analysis to remain open.
- **Round:** 1
- **Status:** Open
- **Raised:** 2026-11-30
- **Client response:** None yet. Not asked in round 1 ([discovery-responses-round-1.md — Items not answered](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md#items-not-answered-in-this-response)).
- **Response source:** None yet
- **Authority check:** Not yet applicable
- **Resulting business decision:** None
- **Affected artifacts:** feature.md: Dependencies; F01-S01 Dependencies
- **Recommended upstream update:** None at present
- **Upstream update recorded:** Not applicable
- **Follow-up / next question:** Not asked. Kept explicit for solution assessment.

## RD-09: Control implications

- **Question:** What control implications does the debit-card replacement capability have?
- **Why raised:** The client's classification rationale expects the change "to require technology and control assessment". The [Initial Change Classification Model](../../../enterprise-inputs/standards/initial-change-classification-model.md) expects standard control-applicability assessments for this classification.
- **Category:** Discovery question
- **Evidence / source:** [client-clarifications.md — Initial classification rationale, Handling of open items, Control participants](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md)
- **Intended respondent / decision authority:** The relevant control functions, which "determine their own applicability, assessment and approval responsibilities". Daniel Mercer, Delivery Lead, "coordinates the identification of appropriate control participants when needed", and "No specific control participant is to be added to the requirements discovery group yet" ([client-clarifications.md — Control participants](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#control-participants)). *Superseded 2026-11-30:* "Not defined in client guidance."
- **Blocking:** Non-blocking (carried to control assessment). The client states that control implications should not be forced to closure during requirements elaboration.
- **Round:** 1
- **Status:** Open
- **Raised:** 2026-11-30
- **Client response:** None yet. Not asked in round 1.
- **Response source:** None yet
- **Authority check:** Not yet applicable
- **Resulting business decision:** None
- **Affected artifacts:** feature.md: Assumptions / open questions, BR-04
- **Recommended upstream update:** None at present
- **Upstream update recorded:** Not applicable
- **Follow-up / next question:** Not asked. Kept explicit for control assessment. Round-2 note: Maya Shah stated "Do not assume lost and stolen cards have identical servicing or control requirements merely because their customer-visible card treatment is similar" ([discovery-responses-round-2.md — RD-10](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-10-scenario-behaviour)). The RD-13 response also lets "any control-specific guidance" remain open. Both fall within this item. Round-3 note: Maya Shah stated that control participants "may influence how these outcomes are satisfied" but "do not have authority to silently change these established business outcomes" ([discovery-responses-round-3.md — RD-13](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#rd-13-fallback-behaviour-authority)). Round-4 note: "Architecture and control representatives will be confirmed when those assessments begin"; Daniel Mercer "coordinates subsequent delivery participation" ([discovery-responses-round-4.md — RD-19](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md#rd-19-ownership-of-items-carried-into-later-activities)).

## RD-10: Scenario-specific behaviour for damaged, lost and stolen cards

- **Question:** For each supported scenario (a damaged card the customer still has, a lost card, a stolen card), what business behaviour must the replacement request have, and where does it differ between the scenarios?
- **Why raised:** RD-01 established the three scenarios but stated: "Do not assume that the damaged, lost and stolen scenarios have identical business behaviour. Their behaviour remains to be elaborated." Until this is known, F01-S01 cannot state scenario-specific acceptance criteria, and it is not known whether the scenarios need separate stories. The customer journey and detailed servicing behaviour are client starting points for discovery. Two related items are expected to follow from this answer: what the customer must provide or choose, and what the confirmation must present. Domain observation, not established client fact: the scenarios may differ in what happens to the existing card, or in what the customer must confirm or be told. These examples only illustrate the question. They are not exhaustive and do not suggest any particular behaviour.
- **Category:** Discovery question
- **Evidence / source:** [discovery-responses-round-1.md — RD-01](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md#rd-01-supported-replacement-scenarios); [client-clarifications.md — Starting points for discovery](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md); [intake-record.md — Open items](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)
- **Intended respondent / decision authority:** Accountable business/product owner, Maya Shah. Required behaviour and business rules are her decisions (Requirements Discovery Guidance). A debit-card servicing SME may supply operational information on existing servicing once named (RD-12). Elena Park (BA) normally drives this elicitation.
- **Blocking:** Blocking. The Requirements Readiness Standard requires significant customer/user behaviours to be represented and acceptance criteria sufficient to establish expected observable behaviour.
- **Round:** 2
- **Status:** Answered
- **Raised:** 2026-11-30
- **Client response:** Established shared behaviour across damaged, lost and stolen: "an eligible customer can identify the debit card requiring replacement"; "the customer can identify the applicable replacement reason"; "before final submission, the customer is told what will happen to the existing card"; "the customer can submit an eligible replacement request"; "successful submission results in confirmation"; "when the scenario cannot be completed digitally, the customer receives appropriate direction." Established scenario-specific behaviour: Damaged: "The existing card may remain usable while replacement is being processed, subject to existing servicing eligibility rules." Lost: "The existing card must no longer be usable once the lost-card replacement is successfully submitted." Stolen: "The existing card must no longer be usable once the stolen-card replacement is successfully submitted." Established scope boundaries: "This capability is for replacement, not temporary card suspension or a 'find my card' journey." "Reporting a lost or stolen card through this capability means requesting replacement, not merely notifying the bank of card status." "Expired/expiring cards remain outside scope." "Do not assume lost and stolen cards have identical servicing or control requirements merely because their customer-visible card treatment is similar."
- **Response source:** [discovery-responses-round-2.md — RD-10](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-10-scenario-behaviour). Decided by Maya Shah, accountable business/product owner; returned by the Client Delivery Lead; recorded 2026-11-30.
- **Authority check:** Has authority. Required behaviour, business rules and scope boundaries are decisions of the accountable business/product owner (Requirements Discovery Guidance).
- **Resulting business decision:** The six shared behaviours above apply to every supported scenario. The existing card may remain usable for a damaged-card replacement, subject to servicing eligibility rules, and must no longer be usable once a lost- or stolen-card replacement is successfully submitted. Temporary suspension, "find my card" and status-only notification are not part of the capability. Lost and stolen stay distinct reasons, with no assumption that their servicing or control requirements are identical.
- **Affected artifacts:** feature.md: Scope, Out of scope, High-level functional requirements (FB-01, FB-02, FB-04, FB-05), Business rules (BR-04), Feature acceptance conditions; F01-S01 (description, F01-S01-AC5 to AC8, unresolved acceptance areas); readiness criteria "Significant customer/user behaviours", "Feature scope and material exclusions"
- **Recommended upstream update:** The scope boundaries clarify, rather than change, the intake scope (a "replacement capability"). Whether they should be added to the intake "Out of scope" field is raised as RD-16.
- **Upstream update recorded:** Not applicable (see RD-16)
- **Follow-up / next question:** RD-17 (customer inputs beyond card and reason, and confirmation content). Lost/stolen servicing or control differences stay with RD-09. Decided to keep the scenarios in one story, F01-S01: the evidence establishes one shared journey with scenario-specific existing-card treatment, which scenario acceptance criteria can express.

## RD-11: Detailed meaning of "active card eligible for replacement"

- **Question:** Under the existing debit-card servicing rules, which card statuses or servicing conditions make a customer's active debit card eligible, or not eligible, for replacement?
- **Why raised:** RD-02 established that the card "must be an active card eligible for replacement" but stated: "The detailed meaning of 'eligible for replacement' is unresolved. The appropriate debit-card servicing SME must confirm the existing card-status or servicing rules." BR-02 cannot state its eligibility boundaries without this.
- **Category:** Discovery question
- **Evidence / source:** [discovery-responses-round-1.md — RD-02](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md#rd-02-eligibility)
- **Intended respondent / decision authority:** The debit-card servicing SME, who provides the existing operational rules. No SME is named yet (RD-12). Under the Requirements Discovery Guidance, if the SME information leads to a scope or business-policy decision, Maya Shah remains accountable for that decision.
- **Blocking:** Blocking. The Requirements Readiness Standard requires applicable business rules to be identified and documented, and eligibility is a business rule for this feature.
- **Round:** 2
- **Status:** Answered
- **Raised:** 2026-11-30
- **Client response:** Existing servicing rules, confirmed by Sofia Bennett: "An active personal-banking debit card can enter the standard replacement process when: the card belongs to the authenticated customer; the card is associated with an open personal-banking relationship; the card has not already been permanently closed or replaced; there is no replacement request already in progress for that card; the card is not subject to a servicing restriction requiring staff intervention." Also: "For damaged-card replacement, the existing card can remain active during the normal replacement period unless another servicing condition requires it to be disabled." "For lost or stolen replacement, the existing card must become unusable as part of accepting the replacement request." "'Active card' by itself is not sufficient eligibility." "Internal servicing conditions requiring assisted handling do not need to be enumerated as individual customer-facing product requirements." Resulting business decision, by Maya Shah: "Digital replacement is available only where the existing debit card satisfies the established standard replacement eligibility rules and no servicing condition requires assisted handling." "If the card does not satisfy that boundary, the customer must be routed appropriately rather than bypassing the servicing restriction."
- **Response source:** [discovery-responses-round-2.md — RD-11](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-11-eligibility). Existing rules confirmed by Sofia Bennett, debit-card servicing SME; decision by Maya Shah, accountable business/product owner; returned by the Client Delivery Lead; recorded 2026-11-30.
- **Authority check:** Has authority. Sofia Bennett is the assigned SME, "authoritative for existing debit-card servicing rules relevant to this discovery" ([discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md)). The resulting scope/policy decision was made by Maya Shah, as the Requirements Discovery Guidance requires.
- **Resulting business decision:** BR-02 now states the card eligibility conditions above. Digital replacement is available only within them and where no servicing condition requires assisted handling. Otherwise the customer is routed appropriately (BR-03), never around the restriction. The internal servicing conditions are not listed one by one as customer-facing requirements. The SME's existing-card treatment is consistent with RD-10: Maya Shah's "once ... successfully submitted" and the SME's "as part of accepting the replacement request" describe the same event, and no contradiction is read into the difference in wording.
- **Affected artifacts:** feature.md: Customer/user groups, Business rules (BR-02, BR-03, BR-04); F01-S01 (F01-S01-AC3 superseded by AC9 and AC10; unresolved acceptance area closed); readiness criterion "Applicable business rules"
- **Recommended upstream update:** None
- **Upstream update recorded:** Not applicable
- **Follow-up / next question:** None

## RD-12: Debit-card servicing SME not yet named

- **Question:** Who is the debit-card servicing SME for CR-2026-0147?
- **Why raised:** The client has established that "A debit-card servicing SME is required" and that "No named debit-card servicing SME has been confirmed yet". The client has directed the eligibility detail (RD-11) to that SME, so RD-11 cannot be answered until one is named.
- **Category:** Discovery question
- **Evidence / source:** [discovery-responses-round-1.md — RD-07, RD-02](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md#rd-07-discovery-participation); [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md)
- **Intended respondent / decision authority:** Everyday Banking Product, which is "responsible for identifying the appropriate debit-card servicing SME". Daniel Mercer, Delivery Lead, is the coordination point for issue ownership (Requirements Discovery Guidance). That does not make him the authority for the assignment.
- **Blocking:** Blocking, because RD-11 is Blocking and depends on it.
- **Round:** 2
- **Status:** Answered
- **Raised:** 2026-11-30
- **Client response:** "The assigned debit-card servicing SME is Sofia Bennett, Senior Manager, Debit Card Servicing Operations." "Sofia is authoritative for existing debit-card servicing rules relevant to this discovery." "Maya Shah remains accountable for CR-2026-0147 scope and business requirements."
- **Response source:** [discovery-responses-round-2.md — RD-12](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-12-debit-card-servicing-sme), returned by the Client Delivery Lead, recorded 2026-11-30; [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md), updated 2026-11-30.
- **Authority check:** As for RD-07: a role assignment recorded by the client in its own participant file and returned by the Client Delivery Lead. The response does not say who in Everyday Banking Product identified Sofia Bennett. It is accepted as a client-recorded role assignment, not a business decision.
- **Resulting business decision:** None (participant assignment). SME: Sofia Bennett.
- **Affected artifacts:** requirements-readiness-assessment.md §2.2; RD-11
- **Recommended upstream update:** Record the named SME in [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md).
- **Upstream update recorded:** Yes ([discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md), updated 2026-11-30)
- **Follow-up / next question:** None

## RD-13: Message and assisted channel when a request cannot be completed digitally

- **Question:** Which reasons for a replacement request not being completed digitally need a different customer message or a different assisted-servicing channel, and what is the appropriate channel for each?
- **Why raised:** RD-03 established the general behaviour but stated: "No single message or assisted channel is established yet. Both may depend on why the request cannot proceed." BR-03 and F01-S01-AC4 therefore cannot yet say which channel the customer is directed to.
- **Category:** Discovery question
- **Evidence / source:** [discovery-responses-round-1.md — RD-03](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md#rd-03-when-a-request-cannot-be-completed-digitally)
- **Intended respondent / decision authority:** Accountable business/product owner, Maya Shah. Detailed message wording may also involve UX, which the Requirements Discovery Guidance expects as the journey is elaborated. UX is not yet established for this change.
- **Blocking:** Potentially blocking. The Client Delivery Lead's readiness position is that "RD-13 does not need every UX/message/channel detail closed before Ready for business review, because the required business outcome is now established" ([client-clarifications.md — Round 2 readiness interpretation](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#round-2-readiness-interpretation)). The remaining detail is therefore carried as RD-15, Non-blocking. Resolved round 3: the business outcomes are decided by Maya Shah ([discovery-responses-round-3.md — RD-13](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#rd-13-fallback-behaviour-authority)), and the Client Delivery Lead states that "RD-13 is sufficiently resolved for requirements readiness" ([client-clarifications.md — Round 3 readiness interpretation](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#round-3-readiness-interpretation)). *Superseded 2026-12-01 (round 2 rationale, superseded by DR3 RD-13 and CC Round 3; marked for IR-001-F01):* "However, the business outcome that position relies on was returned without a recorded deciding role (see Authority check). Whether readiness holds without it is unclear until the deciding role is recorded." *Superseded 2026-11-30:* "Potentially blocking. … It is unclear whether the Requirements Readiness Standard's expectation … needs the channel for each reason before solution assessment, or whether that detail can be developed iteratively." The client position above resolves that question.
- **Round:** 2
- **Status:** Answered (round 3). *Superseded 2026-11-30:* "Open".
- **Raised:** 2026-11-30
- **Client response:** Round 3, decided by Maya Shah, who "as accountable business owner, approves these as business requirements": "when digital replacement cannot be completed, the customer receives appropriate next-step guidance"; "where a lost or stolen replacement cannot be successfully processed digitally, the guidance must enable the customer to obtain prompt assisted service"; "customer-facing messaging must not expose internal processing or technical failure details"; "the customer must not be told that a replacement request was submitted unless submission actually succeeded." Also: "Servicing, UX or control participants may influence how these outcomes are satisfied. They do not have authority to silently change these established business outcomes. Any business-requirement change comes back to Maya." Client Delivery Lead readiness position, round 3: "RD-13 is sufficiently resolved for requirements readiness. Exact wording, UX presentation, assisted channels and applicable control-specific guidance may remain for later activities." *Superseded 2026-11-30 (round 2, recorded as input only because no deciding role was stated):* "For an eligibility or servicing restriction: tell the customer that the replacement cannot be completed digitally; direct the customer to an assisted-servicing option." "Open: The exact assisted channel remains open pending appropriate servicing input." "For a lost or stolen card that cannot be successfully completed digitally: provide clear next-step guidance enabling the customer to obtain prompt assisted service." "Open: Exact wording and channel remain open." "For other situations where digital replacement cannot be completed: provide clear customer-facing guidance; do not expose internal processing or technical detail; do not communicate that a replacement was requested unless submission actually succeeded." "Open: Exact error presentation and wording remain open for later UX elaboration." Client readiness position: "RD-13 is sufficiently resolved for current requirements readiness. Exact wording, UX presentation, assisted channels and any control-specific guidance may remain open for the appropriate later activity."
- **Response source:** Round 3: [discovery-responses-round-3.md — RD-13](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#rd-13-fallback-behaviour-authority), decided by Maya Shah, accountable business owner; returned by the Client Delivery Lead; recorded 2026-11-30. Readiness position: [client-clarifications.md — Round 3 readiness interpretation](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#round-3-readiness-interpretation). Round 2 (superseded as input only): [discovery-responses-round-2.md — RD-13](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-13-unable-to-complete-digitally), which states: "**The response does not state which role made these decisions.**"
- **Authority check:** Has authority (round 3). Required behaviour and business rules are decisions of the accountable business/product owner (Requirements Discovery Guidance), and the round-3 response records Maya Shah as the deciding role. The readiness position is the Client Delivery Lead's, consistent with their recorded responsibility for readiness ([discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md)). *Superseded 2026-11-30 (round 2):* "Not established. … The behaviour content is not accepted as a decision."
- **Resulting business decision:** When digital replacement cannot be completed, the customer receives appropriate next-step guidance. For a lost or stolen replacement that cannot be successfully processed digitally, the guidance enables prompt assisted service. Messaging exposes no internal processing or technical failure details. The customer is not told a replacement request was submitted unless submission actually succeeded. These are business outcomes; servicing, UX or control participants may influence how they are satisfied, and any change returns to Maya Shah. Earlier decisions RD-03 and RD-11 are unchanged. *Superseded 2026-11-30 (round 2):* "None from this response. … Not yet established, pending the deciding role: (a) … (b) … (c) …"
- **Affected artifacts:** feature.md: FB-03, Business rules (BR-03), FAC-2, Assumptions / open questions; F01-S01 (F01-S01-AC4 revised; AC13, AC14 added; Error/exception behaviour; unresolved acceptance area closed); readiness criteria "Important alternative and exception behaviours", "Stories contain acceptance criteria", "Unknowns"
- **Recommended upstream update:** None. The intake "Open items" field, updated under RD-16, already records that applicable assisted-servicing guidance remains subject to progressive refinement.
- **Upstream update recorded:** Not applicable
- **Follow-up / next question:** Exact channel, wording and presentation continue in RD-15. Control-specific guidance stays with RD-09.

## RD-14: Intake constraints field after RD-06

- **Question:** Should the intake record's "Known assumptions / constraints" field, which still reads "To be validated during requirements elaboration", be updated to record the two constraints established in RD-06?
- **Why raised:** RD-06 validated the constraints that the intake field deferred to requirements elaboration, but the client noted that "No upstream update of the intake record's 'Known assumptions / constraints' field was authorized with this response." The [Delivery Principles](../../../enterprise-inputs/guidance/delivery-principles.md) say the upstream artifact should "normally" be corrected, and also that not every historical artifact must contain all later knowledge. The Requirements Readiness Standard asks that information carried forward from intake remains consistent, or that the upstream artifact is corrected where a business decision changed it. The intake "Open items" field similarly still describes the pre-discovery state; the client may wish to consider it at the same time.
- **Category:** Upstream correction
- **Evidence / source:** [intake-record.md — Known assumptions / constraints, Open items](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); [discovery-responses-round-1.md — RD-06](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md#rd-06-known-constraints)
- **Intended respondent / decision authority:** Client guidance does not define who authorizes intake-record corrections in general. For this change, the Client Delivery Lead authorized the earlier intake-record updates (Business owner; Out of scope under RD-04), so is the evident role to ask.
- **Blocking:** Non-blocking (upstream artifact maintenance). Client position: "RD-14 is a non-blocking upstream-artifact maintenance action. It must be completed but does not determine requirements readiness" ([discovery-responses-round-2.md — RD-14](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-14-intake-constraints); [client-clarifications.md — Round 2 readiness interpretation](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#round-2-readiness-interpretation)). *Superseded 2026-11-30:* "Potentially blocking. It is unclear whether the readiness criterion on intake consistency requires this field to be updated …"
- **Round:** 2
- **Status:** Answered
- **Raised:** 2026-11-30
- **Client response:** The Client Delivery Lead "explicitly authorized updating the intake record's 'Known assumptions / constraints' placeholder" with: "Known constraints: The capability must operate within the bank's existing debit-card products and servicing model and is not intended to introduce a new debit-card product or redefine the underlying card product. Human-assisted servicing must remain available for replacement situations that cannot be completed digitally. Other material constraints may be identified through subsequent delivery activities." The Client Delivery Lead also "instructed that no additional assumptions be invented". Applied 2026-11-30.
- **Response source:** [discovery-responses-round-2.md — RD-14](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-14-intake-constraints), Client Delivery Lead, recorded 2026-11-30
- **Authority check:** The Client Delivery Lead authorized the upstream update, as for earlier intake updates to this change. The constraint content is Maya Shah's RD-06 decision.
- **Resulting business decision:** None new. The intake constraints field now matches RD-06.
- **Affected artifacts:** requirements-readiness-assessment.md §3 (intake consistency criterion), §9
- **Recommended upstream update:** If authorized, record in [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md) "Known assumptions / constraints" the RD-06 constraints, marking the earlier wording superseded.
- **Upstream update recorded:** Yes ([intake-record.md — Known assumptions / constraints](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md), updated 2026-11-30, earlier wording marked superseded)
- **Follow-up / next question:** The intake "Open items" field, mentioned when this item was raised, was not addressed by the authorization. It continues in RD-16.

## RD-15: Exact assisted channel, wording and presentation when a request cannot be completed digitally

- **Question:** For each situation in which a replacement request cannot be completed digitally, what is the exact assisted-servicing channel, customer wording and presentation?
- **Why raised:** The RD-13 response leaves these explicitly open ("The exact assisted channel remains open pending appropriate servicing input"; "Exact wording and channel remain open"; "Exact error presentation and wording remain open for later UX elaboration"). The client readiness position allows them to "remain open for the appropriate later activity". They are kept explicit here so they are not lost.
- **Category:** Discovery question
- **Evidence / source:** [discovery-responses-round-2.md — RD-13](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-13-unable-to-complete-digitally); [client-clarifications.md — Round 2 readiness interpretation](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#round-2-readiness-interpretation)
- **Intended respondent / decision authority:** Accountable business/product owner, Maya Shah, for any business decision. UX for wording and presentation (role not yet established for this change). For the channel, the response names "appropriate servicing input". Round 4 (RD-19): "Sofia Bennett contributes to outstanding servicing questions within her authority", "Daniel Mercer coordinates subsequent delivery participation", and "Maya Shah retains authority over business requirements and scope decisions" ([discovery-responses-round-4.md — RD-19](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md#rd-19-ownership-of-items-carried-into-later-activities)). *Superseded 2026-12-01:* "For the channel, the response names 'appropriate servicing input' without naming a role; client evidence does not say which role provides it."
- **Blocking:** Non-blocking (carried to later UX elaboration, or the appropriate later activity, per the client readiness position).
- **Round:** 3
- **Status:** Open
- **Raised:** 2026-11-30
- **Client response:** None yet. Not asked now.
- **Response source:** None yet
- **Authority check:** Not yet applicable
- **Resulting business decision:** None
- **Affected artifacts:** feature.md: BR-03; F01-S01 (Error/exception behaviour, unresolved acceptance area)
- **Recommended upstream update:** None at present
- **Upstream update recorded:** Not applicable
- **Follow-up / next question:** Not asked. Kept explicit for later UX elaboration or the appropriate later activity.

## RD-16: Intake record "Out of scope" and "Open items" after round-2 decisions

- **Question:** Should the intake record be updated (a) to add the scope boundaries Maya Shah established in RD-10 (not temporary card suspension, not a "find my card" journey, not status-only notification of a lost or stolen card) to "Out of scope", and (b) to show that the "Open items" field, which still reads "Eligibility, supported replacement scenarios, customer journey, exception handling and detailed servicing behaviour have not yet been defined", is superseded by the discovery decisions?
- **Why raised:** The [Change / Request Record Standard](../../../enterprise-inputs/templates/change-request-template.md) asks "Out of scope" to "Record explicit exclusions already agreed", and these boundaries are now agreed. The intake "Open items" field still describes the pre-discovery state. The [Delivery Principles](../../../enterprise-inputs/guidance/delivery-principles.md) say upstream artifacts should "normally" be corrected, and superseded information should not look current, while not every historical artifact must contain all later knowledge. The client has authorized specific intake updates item by item (RD-04, RD-05, RD-14) and has not addressed these fields.
- **Category:** Upstream correction
- **Evidence / source:** [intake-record.md — Out of scope, Open items](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); [discovery-responses-round-2.md — RD-10](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-10-scenario-behaviour)
- **Intended respondent / decision authority:** Maya Shah, accountable business/product owner, for the scope content. Client guidance does not define in general who authorizes intake-record corrections. For this change the Client Delivery Lead authorized the RD-04 and RD-14 updates, and Maya Shah authorized the RD-05 update.
- **Blocking:** Non-blocking (upstream artifact maintenance). The client's round-2 interpretation for this change is that "requirements readiness depends on whether the necessary business understanding and decisions exist, not whether every associated documentation-maintenance action has already been executed". The boundaries are treated as clarifying the intake scope, not as a material scope change, so the readiness criterion on capturing scope changes upstream is not engaged. If the client regards them as a material scope change, this value should be revisited.
- **Round:** 3
- **Status:** Answered. *Superseded 2026-11-30:* "Open".
- **Raised:** 2026-11-30
- **Client response:** The Client Delivery Lead "explicitly authorizes updating the intake record" Out of scope field to: "Out of scope: New-card applications; credit-card replacement; routine replacement associated with card expiry or renewal; business-banking debit cards; temporary card suspension; card-location/'find my card' functionality; and status-only lost/stolen reporting where the customer is not requesting card replacement." "These are scope refinements, not a material scope change." The Client Delivery Lead also authorizes replacing the Open items wording with: "Open items: Supported replacement scenarios and the business eligibility boundary have been established during requirements elaboration. Detailed customer-experience treatment, applicable assisted-servicing guidance, and any additional requirements arising from subsequent solution or control assessment remain subject to progressive refinement." Both applied 2026-11-30. Readiness position: "RD-16 is a non-blocking upstream-artifact maintenance action. It must be completed and tracked but does not determine requirements readiness."
- **Response source:** [discovery-responses-round-3.md — RD-16](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#rd-16-authorized-intake-updates), authorized by the Client Delivery Lead, recorded 2026-11-30; [client-clarifications.md — Round 3 readiness interpretation](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#round-3-readiness-interpretation)
- **Authority check:** The Client Delivery Lead authorized the upstream update, as for the RD-04 and RD-14 intake updates. The scope content is Maya Shah's RD-10 decision; the Out of scope wording matches it.
- **Resulting business decision:** None new. The intake Out of scope and Open items fields now reflect the discovery decisions. The client confirms the boundaries are scope refinements, not a material scope change, which matches the earlier working reading.
- **Affected artifacts:** feature.md: Out of scope; requirements-readiness-assessment.md §3 (scope-changes and intake-consistency criteria), §9
- **Recommended upstream update:** If authorized: (a) add the RD-10 scope boundaries to [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md) "Out of scope"; (b) mark the "Open items" wording superseded, or update it to reflect the current position, as the client chooses.
- **Upstream update recorded:** Yes ([intake-record.md — Out of scope, Open items](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md), updated 2026-11-30, earlier wording marked superseded)
- **Follow-up / next question:** None

## RD-17: Customer inputs and confirmation content

- **Question:** Beyond identifying the debit card and the replacement reason, must the customer provide or confirm anything else to make a replacement request? And must the confirmation after successful submission present any information beyond the fact that the request was submitted?
- **Why raised:** RD-10 established that the customer identifies the card and the reason, is told what will happen to the existing card, submits, and receives confirmation. It did not say whether anything else is required or what the confirmation presents. The [User Story Template](../../../enterprise-inputs/templates/user-story-template.md) expects acceptance criteria to cover "information that must be presented to the customer", where applicable. Domain observation, not established client fact: replacement journeys sometimes involve confirming where the replacement card is sent, or telling the customer what to expect next. These examples only illustrate the question. They are not exhaustive and do not suggest that any of them is required. "Nothing further" is a valid answer.
- **Category:** Discovery question
- **Evidence / source:** [discovery-responses-round-2.md — RD-10](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-10-scenario-behaviour); [user-story-template.md — Acceptance criteria expectations](../../../enterprise-inputs/templates/user-story-template.md)
- **Intended respondent / decision authority:** Accountable business/product owner, Maya Shah. Sofia Bennett (SME) may supply existing servicing information. Elena Park (BA) normally drives the elicitation.
- **Blocking:** Potentially blocking. If further inputs or confirmation content are required, they are significant customer behaviours the Requirements Readiness Standard expects to be represented. If not, the RD-10 behaviour is already complete. Which applies is not known.
- **Round:** 3
- **Status:** Answered. *Superseded 2026-11-30:* "Open".
- **Raised:** 2026-11-30
- **Client response:** Information before submission, decided by Maya Shah: "Maya requires the customer to review and confirm the replacement request before submitting it." Before confirmation the customer must be able to understand "which debit card is being replaced"; "the selected replacement reason"; "whether the existing card will remain usable or become unusable as a result of the request"; "the delivery destination currently associated with the replacement, sufficiently for the customer to recognize where the replacement card is expected to be delivered." "Changing the customer's address as part of replacement is outside the scope of this capability." "Do not define the separate process for correcting delivery information here." Successful-submission confirmation, approved by Maya Shah in the authority confirmations: after successful submission the customer must be informed "that the replacement request was successfully submitted"; "which card/request the confirmation relates to"; "the replacement reason"; "the relevant status of the existing card"; "the expected delivery destination"; "any required business-level next step while awaiting replacement." Also: "Do not establish screen layout, exact wording, technical status information or an unconfirmed delivery timeframe." Address-change boundary, confirmed by Maya Shah, with her authorization to add "Changing the customer's address as part of the debit-card replacement journey" to the intake Out of scope field (applied 2026-11-30).
- **Response source:** [discovery-responses-round-3.md — RD-17: Information before submission, RD-17: Successful-submission confirmation, Authority confirmations 1 and 3](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#authority-confirmations). Decided by Maya Shah, accountable business/product owner; returned by the Client Delivery Lead; recorded 2026-11-30. The confirmation section as first returned named no deciding role; the client marks that superseded by Maya Shah's authority confirmation.
- **Authority check:** Has authority. Required behaviour and scope are decisions of the accountable business/product owner (Requirements Discovery Guidance), and each part is recorded as decided or approved by Maya Shah.
- **Resulting business decision:** The customer reviews and confirms the request before submitting, understanding the card, reason, existing-card outcome and current delivery destination. The confirmation presents successful submission, card/request, reason, existing-card status, expected delivery destination and any required business-level next step. Address change during replacement is out of scope; the separate process for correcting delivery information is not defined here. No layout, exact wording, technical status or unconfirmed delivery timeframe is established. Which business-level next steps, if any, are required is not stated (raised as RD-18).
- **Affected artifacts:** feature.md: Out of scope, FB-02, FB-04, BR-04, BR-05, FAC-1; F01-S01 (description; F01-S01-AC6 superseded by AC11; AC12 added; unresolved acceptance area replaced by RD-18); readiness criteria "Significant customer/user behaviours", "Stories contain acceptance criteria"
- **Recommended upstream update:** Add the address-change exclusion to [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md) "Out of scope", as authorized by Maya Shah.
- **Upstream update recorded:** Yes ([intake-record.md — Out of scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md), updated 2026-11-30)
- **Follow-up / next question:** RD-18 (required business-level next steps).

## RD-18: Required business-level next steps in the confirmation

- **Question:** Which business-level next steps, if any, must the confirmation tell the customer while they await the replacement card? If they are not yet known, may they be identified in a later activity, and which?
- **Why raised:** RD-17 established that the confirmation must inform the customer of "any required business-level next step while awaiting replacement", but no next step is identified. Without knowing whether any exist, F01-S01 cannot state a testable criterion for this part of the confirmation. The [Requirements Quality Guidance](../../../enterprise-inputs/guidance/requirements-quality-guidance.md) requires acceptance criteria that product, engineering and testing can interpret the same way, and the [User Story Template](../../../enterprise-inputs/templates/user-story-template.md) expects criteria to cover "information that must be presented to the customer". "None" is a valid answer. The client has said not to establish an unconfirmed delivery timeframe, so this question does not ask for one.
- **Category:** Discovery question
- **Evidence / source:** [discovery-responses-round-3.md — Authority confirmations, 1](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#authority-confirmations)
- **Intended respondent / decision authority:** Accountable business/product owner, Maya Shah. Required behaviour and the information presented to the customer are her decisions (Requirements Discovery Guidance). Sofia Bennett (debit-card servicing SME) may supply information on existing servicing steps; Elena Park (BA) normally drives the elicitation.
- **Blocking:** Potentially blocking. The Requirements Readiness Standard requires "acceptance criteria sufficient to establish expected observable behaviour". It is unclear whether this content must be known before Ready for business review, or whether, like the RD-13 detail, the client allows it to remain open into a later activity. The client's round-3 readiness interpretation covers RD-13 and RD-16, not this point. Round-4 client position (Client Delivery Lead): "RD-18 is sufficiently resolved for requirements readiness" ([client-clarifications.md — Round 4 readiness position](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#round-4-readiness-position)).
- **Round:** 4
- **Status:** Answered (round 4). *Superseded 2026-12-01:* "Open".
- **Raised:** 2026-11-30
- **Client response:** Decided by Maya Shah: she "confirms that no additional specific business-level next steps need to be established before requirements review." Returned by the Client Delivery Lead, with no deciding role named for these statements: "Successful-submission confirmation must communicate any required business-level next steps while the customer awaits replacement." "The customer must understand whether the existing card remains usable. For lost/stolen replacements, the customer must understand that the existing card is no longer usable." "Any additional instructions established through later servicing or UX work should be reflected in requirements where applicable." Client readiness position (Client Delivery Lead): "RD-18 is sufficiently resolved for requirements readiness."
- **Response source:** [discovery-responses-round-4.md — RD-18](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md#rd-18-business-level-next-steps-in-the-confirmation). Decided by Maya Shah, accountable business/product owner; returned by the Client Delivery Lead; recorded 2026-12-01 (the date the Client Delivery Lead provided it is not stated). Readiness position: [client-clarifications.md — Round 4 readiness position](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#round-4-readiness-position).
- **Authority check:** Has authority for the decision. The information presented to the customer is required behaviour, decided by the accountable business/product owner (Requirements Discovery Guidance), and the response records Maya Shah as deciding. The three statements without a named deciding role are recorded as input only. The first two restate decisions Maya Shah already made in RD-17 and the lost/stolen-card invariant, so they add nothing new and do not need separate authority. The third is a process expectation. It is used only to identify the later activity for RD-20, not as a requirement.
- **Resulting business decision:** No specific business-level next step is established for the confirmation, and none needs to be established before requirements review. The BR-05 element "any required business-level next step" stays as stated, but no specific content applies to it now. Next steps identified later through servicing or UX work are tracked in RD-20 and are business decisions for Maya Shah, who "retains authority over business requirements and scope decisions" ([discovery-responses-round-4.md — RD-19](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md#rd-19-ownership-of-items-carried-into-later-activities)).
- **Affected artifacts:** feature.md: BR-05, FAC-1, Assumptions / open questions; F01-S01 (F01-S01-AC12 note; the unresolved acceptance area now links RD-20); readiness criteria "Stories contain acceptance criteria sufficient to establish expected observable behaviour" and "Significant customer/user behaviours"; readiness §4, §8
- **Recommended upstream update:** None. The intake "Open items" field already records that "Detailed customer-experience treatment … remain[s] subject to progressive refinement."
- **Upstream update recorded:** Not applicable
- **Follow-up / next question:** RD-20 (next steps identified through later servicing or UX work), Non-blocking.

## RD-19: Ownership of open items carried into later activities

- **Question:** Who owns the resolution of RD-08 (additional impacted capabilities, systems and dependencies) and of the assisted-channel input left open in RD-15, or does the client accept that these owners are assigned when solution assessment and later UX elaboration begin?
- **Why raised:** The Requirements Readiness Standard says "Ownership should be known where resolution is required." RD-08 is directed to Technology Representatives, a role [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md) records as "Not yet established". For RD-15, Maya Shah is accountable for the business outcomes, and any change to them returns to her ([discovery-responses-round-3.md — RD-13](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#rd-13-fallback-behaviour-authority)). However, the exact assisted channel is "pending appropriate servicing input" without a named role, and UX is not established. RD-09 is not included: the client has said control functions determine their own applicability and Daniel Mercer coordinates their identification. This working self-check has rated the ownership criterion "Partly supported" since round 1. The criterion cannot be rated Supported without client evidence.
- **Category:** Discovery question
- **Evidence / source:** [requirements-readiness-standard.md — Unknowns](../../../enterprise-inputs/standards/requirements-readiness-standard.md); [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md); [discovery-responses-round-2.md — RD-13](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-13-unable-to-complete-digitally)
- **Intended respondent / decision authority:** Delivery Lead, Daniel Mercer. Under the [Requirements Discovery Guidance](../../../enterprise-inputs/guidance/requirements-discovery-guidance.md) the Delivery Lead ensures "unresolved issues have appropriate ownership", and for this change he "coordinates … issue ownership" ([discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md)). This is not a business-rule decision.
- **Blocking:** Potentially blocking. The readiness criterion uses "should", and both items may legitimately remain open into later activities. It is unclear whether naming the owners now is needed for Ready for business review, or whether the client accepts that they are assigned when those activities begin. Round-4 client position (Client Delivery Lead): "RD-19 is non-blocking."
- **Round:** 4
- **Status:** Answered (round 4). *Superseded 2026-12-01:* "Open".
- **Raised:** 2026-11-30
- **Client response:** Provided by the Client Delivery Lead: "The Requirements Readiness Standard does not require named specialists for every later-stage activity before business review." For outstanding items, the client expects that "the item is clearly described; the appropriate subsequent activity is identified; accountability for coordinating resolution is established; no unresolved business decision prevents meaningful solution assessment." Participation and authority for CR-2026-0147: "Daniel Mercer coordinates subsequent delivery participation." "Architecture and control representatives will be confirmed when those assessments begin." "Sofia Bennett contributes to outstanding servicing questions within her authority." "Maya Shah retains authority over business requirements and scope decisions." Readiness position: "RD-19 is non-blocking." The client records that these general statements apply to CR-2026-0147 only, and has not stated that they are reusable guidance.
- **Response source:** [discovery-responses-round-4.md — RD-19](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md#rd-19-ownership-of-items-carried-into-later-activities), provided by the Client Delivery Lead, recorded 2026-12-01; [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md), updated 2026-12-01; [client-clarifications.md — Round 4 readiness position](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#round-4-readiness-position).
- **Authority check:** Accepted. The question was directed to the Delivery Lead, Daniel Mercer, and the response is from the Client Delivery Lead. Client evidence does not say whether these are the same person, and no identity is inferred. The answer is a readiness interpretation and participation position, of the kind the Client Delivery Lead has given for this change in earlier rounds (AD-4, AD-21, AD-28). It confirms Daniel Mercer's coordinating responsibility, and the participation statements are recorded in the client's own participant file. It is not a business-rule decision, and it restates Maya Shah's authority without change.
- **Resulting business decision:** None (no business decision). Readiness consequence for this change: the ownership expectation for outstanding items is met when each item is clearly described, its subsequent activity is identified, accountability for coordinating its resolution is established, and no unresolved business decision prevents meaningful solution assessment. Named specialists are not needed before business review. Coordination: Daniel Mercer. Architecture and control representatives are confirmed when those assessments begin. Servicing input comes from Sofia Bennett within her authority. Business decisions stay with Maya Shah. Applied to RD-08, RD-09, RD-15 and RD-20 in readiness §5.
- **Affected artifacts:** requirements-readiness-assessment.md §2.2, §3 (criterion "Ownership should be known where resolution is required"), §5, §8; RD-08, RD-09, RD-15 (intended respondent)
- **Recommended upstream update:** If owners are named, record them in [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md).
- **Upstream update recorded:** Yes ([discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md), updated 2026-12-01 with participation for subsequent activities; role assignments unchanged)
- **Follow-up / next question:** None

## RD-20: Business-level next steps for the confirmation identified through later work

- **Question:** Does later servicing or UX work establish any specific business-level next steps that the confirmation must tell the customer while they await the replacement card?
- **Why raised:** RD-18 established that no specific next step needs to be established before requirements review. The returned statement "Any additional instructions established through later servicing or UX work should be reflected in requirements where applicable" expects that some may be identified later. This item keeps that possibility explicit and linked from BR-05 and F01-S01, as RD-15 does for the fallback channel and wording.
- **Category:** Discovery question
- **Evidence / source:** [discovery-responses-round-4.md — RD-18](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md#rd-18-business-level-next-steps-in-the-confirmation)
- **Intended respondent / decision authority:** Accountable business/product owner, Maya Shah, for any resulting business requirement. Sofia Bennett (debit-card servicing SME) contributes servicing input within her authority. UX is not yet established for this change. Daniel Mercer coordinates subsequent delivery participation ([discovery-responses-round-4.md — RD-19](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md#rd-19-ownership-of-items-carried-into-later-activities)).
- **Blocking:** Non-blocking (carried to later servicing or UX work). Maya Shah has decided that no specific next step needs to be established before requirements review, and the Client Delivery Lead states that RD-18 is sufficiently resolved for requirements readiness.
- **Round:** 5
- **Status:** Open
- **Raised:** 2026-12-01
- **Client response:** None yet. Not asked now.
- **Response source:** None yet
- **Authority check:** Not yet applicable
- **Resulting business decision:** None
- **Affected artifacts:** feature.md: BR-05, FAC-1, Assumptions / open questions; F01-S01 (F01-S01-AC12, unresolved acceptance area)
- **Recommended upstream update:** None at present
- **Upstream update recorded:** Not applicable
- **Follow-up / next question:** Not asked. Kept explicit for later servicing or UX work.

## RD-21: Business acceptance of the elaborated requirements

- **Question:** Does Maya Shah, as accountable business owner for CR-2026-0147, accept that the elaborated requirements (feature F01 and story F01-S01, as currently recorded) represent the intended business capability sufficiently for solution assessment to begin?
- **Why raised:** The [Requirements Readiness Standard — Business acceptance](../../../enterprise-inputs/standards/requirements-readiness-standard.md) requires this acceptance, and the client applies it to this change: "Maya Shah, as accountable business owner for CR-2026-0147, must accept that the elaborated requirements represent the intended business capability sufficiently for solution assessment to begin" ([client-clarifications.md — Requirements elaboration](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#requirements-elaboration)). In this working self-check, every other readiness expectation is now Supported.
- **Category:** Business acceptance
- **Evidence / source:** [requirements-readiness-standard.md — Business acceptance](../../../enterprise-inputs/standards/requirements-readiness-standard.md); [client-clarifications.md — Requirements elaboration](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#requirements-elaboration); [requirements-discovery-guidance.md](../../../enterprise-inputs/guidance/requirements-discovery-guidance.md) (the accountable business/product owner can "accept the elaborated feature and requirements")
- **Intended respondent / decision authority:** Accountable business/product owner, Maya Shah
- **Blocking:** Blocking (for Accepted for solution assessment). It does not block Ready for business review.
- **Round:** 5
- **Status:** Open
- **Raised:** 2026-12-01
- **Client response:** None yet
- **Response source:** None yet
- **Authority check:** Not yet applicable
- **Resulting business decision:** None
- **Affected artifacts:** feature.md and user-stories.md maturity; requirements-readiness-assessment.md header (Business acceptance), §3 (Business acceptance criterion), §8
- **Recommended upstream update:** None
- **Upstream update recorded:** Not applicable
- **Follow-up / next question:** The Client Delivery Lead's round-4 overall position is that "CR-2026-0147 has sufficient established business requirements to proceed to independent requirements review. This does not constitute final business acceptance" ([client-clarifications.md — Round 4 readiness position](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#round-4-readiness-position)). Client evidence does not say whether acceptance is sought before or after that review, so when to present this item is for the user to decide. Acceptance counts only when recorded in the change folder by Maya Shah and covering the current content. If acceptance-relevant content changes materially before or after it is recorded, the earlier acceptance does not carry over automatically.
