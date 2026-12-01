# Requirements Readiness Assessment (Working): CR-2026-0147

> This is a working self-check by the requirements-elaboration workflow, made by the same
> capability that drafts the requirements. It is not an independent review and not
> business acceptance.

**Request:** Enable customers to request replacement of an existing debit card through digital banking
**Classification:** Moderate digital-channel enhancement
**Workflow status:** Accepted: elaboration complete for this maturity. Open items RD-08, RD-09, RD-15 and RD-20 continue into their later activities (§5). Independent review findings IR-001-C01, C02 and C03 stay open and visible in the [review-findings tracker](review-findings-tracker.md); Maya Shah states they are not conditions of business acceptance (AD-35). *Superseded 2026-12-01 (cause: RD-21):* "Ready for business review: stopping for user decision. Blocking the next maturity state: RD-21 (business acceptance by Maya Shah). Significant open finding for the business review: IR-001-C01 …"
**Feature maturity:** Accepted for solution assessment · **Next maturity state:** None. *Superseded 2026-12-01 (cause: RD-21):* "Ready for business review … · Next maturity state: Accepted for solution assessment"
**Business acceptance:** Provided ([business-acceptance.md](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md); Maya Shah, accountable business/product owner; recorded 2026-12-01, decision date not stated). *Superseded 2026-12-01:* "Not yet provided (RD-21 raised to Maya Shah)"
**Last updated:** 2026-12-01
**Audience:** The accountable business/product owner; the Business Analyst; the Delivery Lead; relevant requirements contributors, as needed. The architect/technology lead may also use it as solution assessment approaches. This is a client position for CR-2026-0147 ([client-clarifications.md — Audience](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#audience-for-the-working-requirements-readiness-assessment)).

## Sources

| Ref | Source (relative link) | Type | Applicability to this change and to requirements elaboration |
|---|---|---|---|
| CR | [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md) | Intake record | Authoritative intake evidence for this change. Updated 2026-11-30 with client authorization: "Out of scope" (RD-04, RD-16, address change under RD-17), "Business rationale" (RD-05), "Known assumptions / constraints" (RD-14), "Open items" (RD-16). |
| CC | [client-clarifications.md](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md) | Change-specific client positions | Readiness position, open-item handling, how the requirements material applies to this change, round-1 process clarifications, round-2 and round-3 readiness interpretations, round-4 readiness position (2026-12-01) |
| DPT | [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md) | Participant assignments | Who holds each discovery role for this change. Role assignments are unchanged since round 2. Participation for subsequent activities was added 2026-12-01. |
| OC | [owner-confirmation.md](../../../enterprise-inputs/changes/CR-2026-0147/owner-confirmation.md) | Owner confirmation (Client Delivery Lead) | Accountable owner and their responsibilities |
| DR1 | [discovery-responses-round-1.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md) | Round-1 discovery responses | Maya Shah's business decisions, returned by the Client Delivery Lead, recorded 2026-11-30 |
| DR2 | [discovery-responses-round-2.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md) | Round-2 discovery responses | Maya Shah's decisions and Sofia Bennett's existing servicing rules, returned by the Client Delivery Lead, recorded 2026-11-30. Its RD-13 content had no recorded deciding role and is superseded for this assessment by DR3. |
| DR3 | [discovery-responses-round-3.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md) | Round-3 discovery responses | Maya Shah's decisions on RD-13 and RD-17, the lost/stolen-card invariant and the address-change boundary; the Client Delivery Lead's RD-16 authorization and lost/stolen business-event interpretation; recorded 2026-11-30 |
| DR4 | [discovery-responses-round-4.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md) | Round-4 discovery responses | Maya Shah's RD-18 decision, and statements returned without a named deciding role (recorded as input); the Client Delivery Lead's RD-19 response and readiness positions; recorded 2026-12-01 (the date provided is not stated) |
| BA | [business-acceptance.md](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md) | Business acceptance (Maya Shah) | Business acceptance of the current requirements package by the accountable business owner, with her positions on IR-001-C01, C02 and C03 and on deferred/open items. Relayed by the user of this workspace (relaying role not stated); recorded 2026-12-01 (decision date not stated). The package identification (feature.md and user-stories.md, unchanged since commit `822b801`) was recorded by the main agent. |
| FT | [feature-template.md](../../../enterprise-inputs/templates/feature-template.md) | Feature Template | Established for moderate digital-channel enhancements; governs feature structure |
| UST | [user-story-template.md](../../../enterprise-inputs/templates/user-story-template.md) | User Story Template | Established for moderate digital-channel enhancements; governs story structure and acceptance criteria |
| RRS | [requirements-readiness-standard.md](../../../enterprise-inputs/standards/requirements-readiness-standard.md) | Requirements Readiness Standard | Established for moderate digital-channel enhancements; applied to this change by CC |
| RQG | [requirements-quality-guidance.md](../../../enterprise-inputs/guidance/requirements-quality-guidance.md) | Requirements Quality Guidance | Established for moderate digital-channel enhancements; applied to this change by CC |
| RDG | [requirements-discovery-guidance.md](../../../enterprise-inputs/guidance/requirements-discovery-guidance.md) | Requirements Discovery Guidance | Applies generally to requirements discovery; applied to this change by CC |
| DP | [delivery-principles.md](../../../enterprise-inputs/guidance/delivery-principles.md) | Delivery Principles | Applies across delivery activities (upstream integrity, progressive resolution, history) |
| IRS | [intake-readiness-standard.md](../../../enterprise-inputs/standards/intake-readiness-standard.md) | Intake Readiness Standard | Used only for the entry check |
| IRG | [intake-review-guidance.md](../../../enterprise-inputs/guidance/intake-review-guidance.md) | Intake Review Guidance | Used only for the entry check (an entry condition must be resolved before elaboration) |
| CCM | [initial-change-classification-model.md](../../../enterprise-inputs/standards/initial-change-classification-model.md) | Classification model | Confirms that architecture and control-applicability assessments are expected later |
| CRT | [change-request-template.md](../../../enterprise-inputs/templates/change-request-template.md) | Change / Request Record Standard | Used only to identify upstream corrections (RD-05, RD-16) |

Material considered but not applied: none. All client material in `templates/`, `standards/` and `guidance/` was re-read on 2026-12-01. None of it has changed since the previous pass. The client records its round-2 to round-4 general statements (on readiness, documentation maintenance, and the handling and ownership of outstanding items) for CR-2026-0147 only, and they are applied only to this change. Material from other change requests was not used.

## 1. Entry check

| Entry condition | Client evidence | Status |
|---|---|---|
| IRS criteria 1–10 for an accepted moderate change | CR status "Accepted for requirements elaboration" | Met |
| Accountable business/product owner confirmed before elaboration begins (CC, IRG exception) | OC: Maya Shah confirmed by the Client Delivery Lead. CC current readiness position: "CR-2026-0147 can now begin requirements elaboration." CR Business owner field updated with client authorization. | Met (resolved) |

Re-checked 2026-11-30 because the intake record changed again. The only changes in this pass are the authorized updates to "Out of scope" (RD-16, address change) and "Open items" (RD-16). The status and entry conditions are unaffected.

Not re-checked on 2026-12-01: the intake record has not changed since the previous pass.

Delivery context, not client evidence: [intake-readiness-assessment.md](../intake-readiness-assessment.md) concludes "ready for requirements elaboration" with the entry condition closed. This agrees with the client evidence. Its carried-forward items (UR-1 to UR-9, Q2 to Q4, SF-1 to SF-3) were used to find discovery items. SF-2 (date raised) and SF-3 (intake decision field) are intake-record formatting matters that do not affect requirements, so they were not carried into this log.

## 2. Evidence base

### 2.1 Established facts and approved decisions

| ID | Fact or decision | Decided by (role) | Source |
|---|---|---|---|
| EF-1 | Problem: customers have limited self-service options to replace an existing debit card and may need to contact the bank or visit a branch | Intake (requestor: Digital Banking Product) | CR |
| EF-2 | Expected outcome: more customers complete an eligible debit-card replacement request through digital banking without assisted servicing | Intake | CR |
| EF-3 | Scope: a debit-card replacement capability in the existing authenticated digital-banking experience, supporting appropriate replacement requests for existing debit cards and confirming submission to the customer | Intake | CR |
| EF-4 | Out of scope: new-card applications; credit-card replacement. *Extended by AD-9, AD-15, AD-26 and AD-27.* | Intake | CR |
| EF-5 | Affected customers: existing personal-banking customers using authenticated digital banking | Intake | CR |
| EF-6 | Known affected capability and dependency: existing debit-card servicing capability within digital banking | Intake | CR |
| EF-7 | Priority Medium; targeted for a future digital-banking release; timing not committed | Intake | CR |
| EF-8 | Classification: Moderate digital-channel enhancement | Client intake assessment | CR, CC |
| AD-1 | Maya Shah is the accountable business/product owner | Client Delivery Lead | OC, CR |
| AD-2 | CR-2026-0147 can begin requirements elaboration | Client Delivery Lead | CC |
| AD-3 | Traceability CR-2026-0147 → Feature → Story → Acceptance Criteria is required; Maya Shah must accept the elaborated requirements before solution assessment | Client (change-specific application of RRS, RQG, RDG) | CC |
| AD-4 | Impacted systems, technical dependencies and control implications need not be forced to closure during elaboration | Client Delivery Lead | CC |
| AD-5 | Supported scenarios: a damaged card the customer still has; a lost card; a stolen card. They are not to be assumed identical in behaviour. | Accountable business/product owner (Maya Shah) | DR1 RD-01 |
| AD-6 | Routine card expiry/renewal is excluded and stays with the existing renewal process | Accountable business/product owner (Maya Shah) | DR1 RD-01, RD-04 |
| AD-7 | Eligibility: existing personal-banking customer using authenticated digital banking; card belongs to that customer; card is active and eligible for replacement; request concerns a supported scenario. *Detailed by AD-17 and AD-18.* | Accountable business/product owner (Maya Shah) | DR1 RD-02 |
| AD-8 | When a request cannot be completed digitally: the customer is told so and directed to an appropriate assisted-servicing channel, and internal processing or technical failure information is not exposed. *Extended by AD-22.* | Accountable business/product owner (Maya Shah) | DR1 RD-03 |
| AD-9 | Exclusions: new-card applications; credit-card replacement; routine card expiry/renewal; business-banking debit cards. Reflected in the intake record with the Client Delivery Lead's authorization. | Accountable business/product owner (Maya Shah); upstream update authorized by the Client Delivery Lead | DR1 RD-04, CR |
| AD-10 | Constraints: operate within the existing debit-card products and servicing model, with no new product or product redefinition; human-assisted servicing remains available when replacement cannot be completed digitally; no speculative regulatory, security, fraud or technical constraints are to be added. Now also in the intake record (AD-19). | Accountable business/product owner (Maya Shah) | DR1 RD-06 |
| AD-11 | Business rationale authority: Maya Shah provides and confirms it; Elena Park (BA) may document it; Maya Shah must confirm it before the intake record is corrected | Client Delivery Lead | CC |
| AD-12 | Control participants: Daniel Mercer coordinates identification when needed; control functions determine their own applicability, assessment and approval responsibilities; none is added to the discovery group yet | Client Delivery Lead | CC, DPT |
| AD-13 | Shared behaviour for every scenario: identify the card; identify the reason; be told before final submission what will happen to the existing card; submit; confirmation on successful submission; appropriate direction when the request cannot be completed digitally | Accountable business/product owner (Maya Shah) | DR2 RD-10 |
| AD-14 | Existing-card treatment: damaged, the card may remain usable while the replacement is processed, subject to existing servicing eligibility rules; lost or stolen, the card must no longer be usable once the replacement is successfully submitted. *Refined by AD-25.* | Accountable business/product owner (Maya Shah) | DR2 RD-10 |
| AD-15 | Scope boundaries: replacement, not temporary suspension or "find my card"; reporting lost or stolen means requesting replacement, not just notifying status; expired/expiring cards are out of scope; lost and stolen are not assumed to have identical servicing or control requirements | Accountable business/product owner (Maya Shah) | DR2 RD-10 |
| AD-16 | Debit-card servicing SME: Sofia Bennett, authoritative for existing debit-card servicing rules | Client-recorded role assignment | DR2 RD-12, DPT |
| AD-17 | Existing standard replacement eligibility rules: card belongs to the authenticated customer; open personal-banking relationship; not already permanently closed or replaced; no replacement already in progress; no servicing restriction requiring staff intervention. "Active card" alone is not sufficient. Internal servicing conditions are not listed as individual customer-facing requirements. Existing-card treatment as in AD-14. | Debit-card servicing SME (Sofia Bennett) | DR2 RD-11 |
| AD-18 | Digital replacement only where the card meets the standard replacement eligibility rules and no servicing condition requires assisted handling; otherwise the customer is routed appropriately rather than bypassing the restriction | Accountable business/product owner (Maya Shah) | DR2 RD-11 |
| AD-19 | Intake "Known assumptions / constraints" updated with the RD-06 constraints; no additional assumptions to be invented | Client Delivery Lead (authorized) | DR2 RD-14, CR |
| AD-20 | Business rationale confirmed and added to the intake record | Accountable business/product owner (Maya Shah) | DR2 RD-05, CR |
| AD-21 | Round-2 readiness interpretation for this change: RD-13 detail (UX, message, channel) need not close before Ready for business review; RD-14 is non-blocking maintenance; readiness depends on business understanding and decisions, not on whether every documentation-maintenance action has been executed | Client Delivery Lead | CC |
| AD-22 | When digital replacement cannot be completed: appropriate next-step guidance; for lost or stolen, guidance enabling prompt assisted service; no internal processing or technical failure details; not told a request was submitted unless submission actually succeeded. Servicing, UX or control participants may influence how, not silently change these outcomes; changes return to Maya Shah. | Accountable business/product owner (Maya Shah) | DR3 RD-13 |
| AD-23 | The customer reviews and confirms the request before submitting, and before confirming can understand: the card; the reason; whether the existing card will remain usable or become unusable; the delivery destination currently associated with the replacement, sufficiently to recognize it | Accountable business/product owner (Maya Shah) | DR3 RD-17 |
| AD-24 | After successful submission the customer is informed: successful submission; which card/request; reason; relevant existing-card status; expected delivery destination; any required business-level next step while awaiting replacement. No screen layout, exact wording, technical status information or unconfirmed delivery timeframe is established. | Accountable business/product owner (Maya Shah) | DR3 RD-17, Authority confirmation 1 |
| AD-25 | Lost/stolen invariant: successful acceptance of the replacement request means the existing card must no longer be usable; a lost/stolen replacement must not be represented as successfully accepted while the existing card is represented as still usable | Accountable business/product owner (Maya Shah), based on the SME's existing servicing rules | DR3 Authority confirmation 2 |
| AD-26 | Changing the customer's address as part of the replacement journey is out of scope; the separate process for correcting delivery information is not defined here. Added to the intake record with Maya Shah's authorization. | Accountable business/product owner (Maya Shah) | DR3 RD-17, Authority confirmation 3, CR |
| AD-27 | Intake "Out of scope" now lists the RD-10 boundaries, and intake "Open items" reflects the current position. These are scope refinements, not a material scope change. | Client Delivery Lead (authorized) | DR3 RD-16, CR |
| AD-28 | Round-3 readiness interpretation for this change: RD-13 is sufficiently resolved; exact wording, UX presentation, assisted channels and applicable control-specific guidance may remain for later activities; RD-16 is non-blocking maintenance that must be completed and tracked | Client Delivery Lead | CC |
| AD-29 | "Successfully submitted" (RD-10) and "accepted replacement request" (RD-11) describe the same business boundary; the internal sequence of submission, acceptance and card-status processing is not decomposed during elaboration | Client Delivery Lead (interpretation; no business decision-maker named). Consistent with Maya Shah's approved wording in AD-25. | DR3 Lost/stolen business-event interpretation |
| AD-30 | No specific business-level next step is established for the successful-submission confirmation, and none needs to be established before requirements review. Statements returned without a named deciding role restate AD-24 and AD-25, or expect later servicing or UX instructions to be reflected where applicable; they are recorded as input. | Accountable business/product owner (Maya Shah) | DR4 RD-18 |
| AD-31 | For this change, the readiness ownership expectation does not require named specialists for every later-stage activity before business review. For each outstanding item the client expects: a clear description; the subsequent activity identified; accountability for coordinating resolution established; no unresolved business decision that prevents meaningful solution assessment. RD-18 is sufficiently resolved and RD-19 is non-blocking. | Client Delivery Lead | DR4 RD-19, CC |
| AD-32 | Subsequent participation: Daniel Mercer coordinates subsequent delivery participation; architecture and control representatives will be confirmed when those assessments begin; Sofia Bennett contributes to outstanding servicing questions within her authority; Maya Shah retains authority over business requirements and scope decisions | Client Delivery Lead; recorded in DPT | DR4 RD-19, DPT |
| AD-33 | Overall position: "CR-2026-0147 has sufficient established business requirements to proceed to independent requirements review. This does not constitute final business acceptance." | Client Delivery Lead | CC |
| AD-34 | Business acceptance: Maya Shah accepts "the current Feature, User Story and Acceptance Criteria package as sufficiently complete and accurate to proceed into solution assessment". The acceptance "is unconditional with respect to requirements readiness". The package accurately represents the intended business capability. The remaining deferred/open items may progress into their later delivery activities. The acceptance does not imply that deferred items are resolved, and it is not architecture, control, UX or solution-design approval. | Accountable business/product owner (Maya Shah) | BA |
| AD-35 | C01, C02 and C03 (IR-001 finding IDs) are not conditions of business acceptance. C01: no business-requirement change is required; the existing card "may remain usable during the replacement period unless an applicable servicing condition requires otherwise"; C01 may remain visible as a refinement consideration. C02: no change to the lost/stolen requirement; "Any later distinction among receipt, validation, acceptance or processing belongs to subsequent solution work." C03: the workflow keys provide sufficient traceability; no client work-management identifiers are to be invented; C03 remains visible. | Accountable business/product owner (Maya Shah) | BA |

Unresolved (not facts): business acceptance (RD-21); any business-level next steps that later servicing or UX work identifies (RD-20); exact channel, wording and presentation (RD-15); additional systems and dependencies (RD-08); control implications (RD-09). *Superseded 2026-12-01:* "which business-level next steps, if any, the confirmation must present (RD-18); ownership of RD-08 and of the RD-15 channel input (RD-19); …"

### 2.2 Participants

| Role (client guidance) | Holder for this change | Source |
|---|---|---|
| Accountable business/product owner | Maya Shah, Senior Product Manager, Everyday Banking | DPT, OC |
| Business Analyst | Elena Park, Senior Business Analyst, Digital Banking. Assigned 2026-11-30. *Previously: "Not established (RD-07)".* | DPT, DR1 |
| Delivery Lead | Daniel Mercer, Delivery Lead, Digital Banking. Coordinates delivery progression, dependencies, readiness and issue ownership, delivery-team assignments and identification of control participants. Coordinates subsequent delivery participation (2026-12-01). Not the authority for business rules. | DPT, DR4 |
| Subject-Matter Experts | Sofia Bennett, Senior Manager, Debit Card Servicing Operations: debit-card servicing SME. Assigned 2026-11-30. Contributes to outstanding servicing questions within her authority (2026-12-01). *Previously: "A debit-card servicing SME is required; no named individual yet (RD-12)".* | DPT, DR2, DR4 |
| UX | Not established. RDG expects UX involvement as the journey is elaborated (relevant to RD-15 and RD-20). | DPT |
| Technology Representatives | Not established. Architecture representatives will be confirmed when solution assessment begins (relevant to RD-08). *Previously: "Not established (RD-08, RD-19)".* | DPT, DR4 |
| Control participants (recorded in DPT; not a role in RDG) | None added to the discovery group. Daniel Mercer coordinates identification when needed. Control representatives will be confirmed when control assessment begins. | DPT, CC, DR4 |

### 2.3 Client starting points and expectations for elaboration

- Starting areas: eligibility, supported replacement scenarios, customer journey, exception handling and detailed servicing behaviour. Further questions are expected to come from the answers (CC, RDG progressive discovery). All five areas are now established at business level. Confirmation next-step content was decided under RD-18; any next steps identified later are tracked in RD-20.
- Systems, technical dependencies and control implications may stay open into solution or control assessment (CC).
- Exact wording, UX presentation, assisted channels and control-specific guidance for RD-13 may stay open for later activities. Readiness depends on business understanding and decisions, not on documentation maintenance (CC, AD-21, AD-28).
- The feature must trace to CR-2026-0147, and Maya Shah must accept the requirements (CC).
- No speculative regulatory, security, fraud or technical constraints, and no additional assumptions, are to be added (DR1 RD-06, DR2 RD-14). No screen layout, exact wording, technical status information or unconfirmed delivery timeframe is to be established (DR3 RD-17). The internal sequence of submission, acceptance and card-status processing is not to be decomposed (DR3).
- Round-4 positions (CC, DR4): RD-18 is sufficiently resolved; RD-19 is non-blocking; outstanding items are handled by the four client expectations in AD-31; the change can proceed to independent requirements review, which is not final business acceptance (AD-33). Whether to start that review is the user's decision. This workflow does not start it.

## 3. Readiness criteria (working status)

Applicable standard: [Requirements Readiness Standard](../../../enterprise-inputs/standards/requirements-readiness-standard.md).

> The status terms below are owned by the requirements-elaboration workflow for this working self-check. They are not client-defined policy.

| Criterion (client structure and wording) | Working status | Evidence and notes | Discovery items |
|---|---|---|---|
| **Business intent and scope:** The business objective remains clear and consistent with the accepted change request. | Supported | The feature objective is taken from CR Expected outcome; the rationale is recorded upstream and in the feature. | RD-05 |
| Feature scope and material exclusions are defined sufficiently for solution assessment. | Supported | Scenarios (BR-01), exclusions including the RD-10 boundaries and the address-change boundary, and the product/servicing-model constraint are established. | — |
| Intended customer/user populations are identified. | Supported | Personal-banking customers using authenticated digital banking; business-banking excluded; card eligibility in BR-02. | — |
| Material scope changes from intake have been captured back into the appropriate upstream information. | Supported | The RD-04, RD-10 and address-change exclusions are recorded upstream. The client confirms the RD-10 boundaries are refinements, not a material scope change (RD-16). | RD-04, RD-16, RD-17 |
| **Required behaviour:** Significant customer/user behaviours are represented by requirements. | Supported (was Partly supported) | FB-01 to FB-05, BR-05 and F01-S01-AC1 to AC15 (AC3, AC6 superseded) represent the journey, review and confirmation, confirmation content, existing-card treatment and fallback. Next-step content is decided: no specific step needs to be established before requirements review (RD-18). Any identified later are tracked in RD-20 (Non-blocking). | RD-17, RD-18, RD-20 |
| Applicable business rules have been identified and documented. | Supported | BR-01 to BR-05. | — |
| Important alternative and exception behaviours known from business discovery are represented. | Supported (was Partly supported) | BR-03 and F01-S01-AC4, AC10, AC13, AC14 now include Maya Shah's RD-13 decisions. Exact channel and wording may stay open (RD-15, AD-28). | RD-13, RD-15 |
| Stories contain acceptance criteria sufficient to establish expected observable behaviour. | Supported (was Partly supported) | F01-S01-AC1, AC2, AC4, AC5, AC7 to AC15 cover success, eligibility boundaries, review and confirmation, confirmation content, existing-card treatment and exception behaviour. Maya Shah decided that no specific business-level next step needs to be established before requirements review, so AC12 covers all established confirmation content. The Client Delivery Lead states that RD-18 is sufficiently resolved. Any next steps identified later stay visible as an unresolved acceptance area (RD-20). **Challenged 2026-12-01:** independent review finding IR-001-C01 (Potentially blocking, awaiting Maya Shah's decision) questions whether the permissive wording in BR-04 and F01-S01-AC7 establishes observable behaviour for the existing card in the damaged scenario. The status is not changed while the finding is unresolved, and it is not reaffirmed. By the user's workflow decision (2026-12-01), the finding does not prevent the business review. It is carried into that review as a significant open finding, and it may prevent business acceptance. See the [review-findings tracker](review-findings-tracker.md). *Update 2026-12-01:* Maya Shah states that no business-requirement change is required for C01, that C01 is not a condition of business acceptance, and that it may remain visible as a refinement consideration (AD-35). | RD-18, RD-20; IR-001-C01 |
| Requirements do not prescribe technical implementation unless there is a genuine business or organizational constraint requiring it. | Supported | No implementation language. Layout, wording, technical status and internal processing sequence are deliberately not specified, as the client instructed. | — |
| **Traceability and consistency:** The feature traces to the originating change request. | Supported | F01 links CR-2026-0147 | — |
| Stories trace to the feature. | Supported | F01-S01 → F01 (FB-01 to FB-05) | — |
| Stories, acceptance criteria, business rules and feature-level scope do not materially contradict each other. | Supported | No contradictions found (see §6) | — |
| Information carried forward from intake remains consistent, or the authoritative upstream artifact has been corrected where a business decision changed it. | Supported | Rationale, constraints, Out of scope and Open items are now recorded upstream (RD-05, RD-14, RD-16, RD-17). | RD-05, RD-14, RD-16, RD-17 |
| **Unknowns:** There cannot be an unresolved business requirement or scope decision that prevents the architecture team from understanding what it is being asked to assess. | Supported | RD-13, RD-17 and RD-18 are decided. No open item is a business requirement or scope decision. RD-20 concerns possible later content within an established behaviour. | RD-18, RD-20 |
| Remaining open items must be explicit. | Supported | All open items are in the log and linked from the feature and story | RD-08, RD-09, RD-15, RD-20, RD-21 |
| Ownership should be known where resolution is required. | Supported (was Partly supported) | Assessed against the Client Delivery Lead's expectations for outstanding items on this change (AD-31): each item is clearly described, its subsequent activity is identified, accountability for coordinating its resolution is established, and no unresolved business decision prevents meaningful solution assessment. Named specialists are not required before business review. Coordination: Daniel Mercer for subsequent delivery participation (AD-32). See §5. | RD-19, RD-08, RD-09, RD-15, RD-20 |
| Items legitimately dependent on technical analysis, architecture or control assessment may remain open. | Supported | RD-08 and RD-09 are carried to solution and control assessment (CC). RD-15 is carried to later UX elaboration / appropriate later activity (AD-28). RD-20 is carried to later servicing or UX work (AD-30). | RD-08, RD-09, RD-15, RD-20 |
| **Business acceptance:** The accountable business owner for the change must accept that the elaborated requirements represent the intended business capability sufficiently for solution assessment to begin. | Supported (was Not yet supported) | Maya Shah, the accountable business owner, accepts the current package as sufficient to proceed into solution assessment, unconditionally with respect to requirements readiness (AD-34, BA). The acceptance covers the current content: feature.md and user-stories.md are unchanged since commit `822b801`. | RD-21 |

## 4. Missing business or scope decisions

| Decision needed | RD item | Role with authority |
|---|---|---|
| None | — | — |

No business or scope decision is outstanding. *Superseded 2026-12-01 (cause: RD-21 answered):* the row "Acceptance that the elaborated requirements represent the intended business capability sufficiently for solution assessment to begin | RD-21 | Accountable business/product owner (Maya Shah)". *Superseded 2026-12-01 (cause: RD-18, RD-19):* the row "Which business-level next steps, if any, the confirmation must tell the customer … | RD-18 | Maya Shah" and the note that RD-19 was listed in §8.

## 5. Unknowns that may continue into a later activity

| Item | Unknown | Continues into | Owner |
|---|---|---|---|
| RD-08 | Additional impacted capabilities, systems and dependencies | Solution assessment | Coordination: Daniel Mercer. Architecture representatives will be confirmed when solution assessment begins. Maya Shah decides any resulting business requirement. (AD-32) |
| RD-09 | Control implications, including any lost/stolen differences and control-specific guidance for the fallback path | Control assessment | Relevant control functions determine their own applicability. Control representatives will be confirmed when control assessment begins. Coordination: Daniel Mercer. (CC, AD-32) |
| RD-15 | Exact assisted channel, wording and presentation when a request cannot be completed digitally | Later UX elaboration / appropriate later activity (AD-28) | Maya Shah for business outcomes; Sofia Bennett for servicing input within her authority; UX not established. Coordination: Daniel Mercer. (AD-32) |
| RD-20 | Business-level next steps for the confirmation, if later work identifies any | Later servicing or UX work (AD-30) | Maya Shah for any resulting requirement; Sofia Bennett for servicing input within her authority; UX not established. Coordination: Daniel Mercer. (AD-32) |

Each row meets the client's expectations for outstanding items on this change (AD-31). Maya Shah confirms these items may progress into their appropriate later delivery activities while remaining visible and traceable, and that her acceptance does not resolve them (AD-34, BA). *Superseded 2026-12-01 (cause: RD-19):* owner entries "Technology Representatives (not yet assigned; RD-19)" for RD-08 and "servicing input (role not named; RD-19)" for RD-15.

## 6. Traceability and consistency

- CR-2026-0147 → F01: linked. Scope, context, rationale, constraints, objective and exclusions cite CR. The feature's exclusions now match the intake "Out of scope" field in full.
- F01 → stories: FB-01 to FB-05 are covered by F01-S01. BR-01 to BR-05 are referenced from F01-S01.
- F01-S01 → acceptance criteria:
  - AC1: FB-01 success path, FB-02
  - AC2: BR-01
  - AC4: FB-03, BR-03
  - AC5: FB-04, BR-01
  - AC7, AC8: FB-05, BR-04
  - AC9: BR-02
  - AC10: BR-02, BR-03
  - AC11: FB-04, BR-04, BR-05 (review and confirm)
  - AC12: FB-02, BR-05 (confirmation content)
  - AC13, AC14: FB-03, BR-03
  - AC15: FB-05, BR-04 (lost/stolen invariant)
  - AC3 and AC6 are superseded. Unresolved acceptance areas link RD-20 and RD-15 (earlier: RD-18 and RD-15).
- Contradictions: none found.
  - Lost/stolen: AC8 ("when it is submitted successfully") and Maya Shah's approved wording ("successful acceptance of the replacement request") are the same boundary, as the Client Delivery Lead's interpretation confirms (AD-29). Whether Maya Shah endorses this equivalence stays open under IR-001-C02 (Non-blocking; Deferred to solution assessment on her decision that any later distinction "belongs to subsequent solution work", AD-35).
  - Damaged: the pre-submission disclosure ("whether the existing card will remain usable or become unusable") is consistent with BR-04's "may remain usable … unless another servicing condition requires it to be disabled". The default outcome, and the "active" / "usable" wording in AC7, stay open under IR-001-C01 (Non-blocking; Deferred as a visible refinement consideration, AD-35). *Earlier (2026-12-01):* "(Potentially blocking)".
  - Delivery destination: the customer recognizes it before confirming; changing it is out of scope; the correction process is not defined here. No criterion requires the customer to change or correct it.
  - Round-4 statements returned without a named deciding role (DR4 RD-18) are consistent with BR-04, BR-05, AC11, AC12 and AC15. The customer understands whether the existing card remains usable, and for lost or stolen that it is no longer usable.

## 7. Working checks

| # | Check | Result (Pass / Defect fixed / Open) | Notes and items |
|---|---|---|---|
| 1 | Required feature fields | Pass | All 13 required fields are present. Feature ID is "Not yet assigned" (it awaits the work-management system). It is tracked under IR-001-C03, not as a discovery item. By the user's workflow decision (2026-12-01), client work-management IDs are assigned outside this file-based lab, the stable workflow keys (F01, F01-S01) provide internal traceability until client system IDs are available, and no business-discovery item is created only for missing external IDs. This is a workflow decision, not a client decision. No optional feature field is supported by evidence. *Earlier (2026-12-01):* Open (unlinked identifier, IR-001-C03); before that, Pass. |
| 2 | Required story fields | Pass | All required fields are present for F01-S01. The workflow key F01-S01 is used as Story ID, with the client identifier not yet assigned (see check 6). |
| 3 | Change request → feature traceability | Pass | — |
| 4 | Feature → story traceability | Pass | BR-05 added and referenced from F01-S01 |
| 5 | Acceptance criteria present | Pass | AC1, AC2, AC4, AC5, AC7 to AC15, plus explicit unresolved areas (RD-20, RD-15) |
| 6 | Open questions and owners | Pass | The unassigned Feature ID and F01-S01 client identifier are tracked under IR-001-C03, not as discovery items, by the user's workflow decision (see check 1). *Earlier (2026-12-01):* Open; before that, Pass. Every other unresolved value links RD-08, RD-09, RD-15, RD-20 or RD-21. The RD-18 links were replaced. Each item names its respondent role and coordination (AD-32), and states where UX is not established. |
| 7 | Consistency | Pass | See §6 |
| 8 | Implementation language | Pass | — |
| 9 | Unsupported facts or hidden assumptions | Pass | The Client Delivery Lead's business-event interpretation is labelled as theirs, not as a business decision; BR-04 uses Maya Shah's approved wording. No delivery timeframe or next-step content is assumed. Round-4 statements returned without a named deciding role are recorded as input, not decisions. Domain observations appear only in the log. |
| 10 | Maturity labels | Pass | Accepted for solution assessment is supported for F01 and F01-S01. The conditions for Ready for business review continue to hold (see the earlier note below). Business acceptance is recorded in the change folder by Maya Shah, the role the Requirements Readiness Standard and CC require, and it covers the current content (AD-34). The feature's maturity does not exceed its story's, and the terminology statement is present. *Earlier (2026-12-01):* Ready for business review is kept for F01 and F01-S01 by the user's workflow decision (2026-12-01, user instruction in session; a workflow authorization, not client evidence). The decision's rationale: Ready for business review means the package is sufficiently mature to be presented for business review. It does not mean every independent-review finding is resolved, or that business acceptance has been provided. IR-001-C01 stays a significant open finding for the business review. It may prevent business acceptance or progression to Accepted for solution assessment, but it does not prevent the review itself. Checks 1 and 6 pass under the same decision (IR-001-C03). Every §3 expectation except business acceptance stays Supported (one is marked challenged by IR-001-C01). No open discovery item is Potentially blocking. RD-21 blocks only Accepted for solution assessment. The feature's maturity does not exceed its story's, and the terminology statement is present. *Earlier (2026-12-01):* Open ("Ready for business review is under reconsideration … The user decides whether to hold or step back the state."); before that, Pass. "Ready for business review is supported for F01 and F01-S01: every expectation in §3 is Supported except business acceptance; no Blocking or Potentially blocking item stands in the way of this state; no check is Open. RD-21 blocks only Accepted for solution assessment. The feature's maturity does not exceed its story's. The terminology statement is present." *Earlier (2026-11-30):* "Ready for business review is not claimed because RD-18 and RD-19 are open and Potentially blocking." |
| 11 | Decisions applied consistently | Defect fixed | 2026-12-01: The RD-13 summary row and Blocking field in the discovery log still showed the round-2 authority doubt as current. They are now marked superseded, citing DR3 RD-13 and CC Round 3 (IR-001-F01, verified). *Earlier (2026-12-01):* Pass. The RD-18 and RD-19 outcomes are reflected in BR-05, FAC-1, the open-question tables, F01-S01 (AC12 note, unresolved area, open questions), §2 to §9, and RD-08, RD-09 and RD-15. Superseded content is moved to history. *Earlier (2026-11-30):* Defect fixed (F01-S01-AC6 superseded by AC11). |
| 12 | Outstanding upstream corrections | Pass | All recommended upstream corrections (RD-04, RD-05, RD-07, RD-12, RD-14, RD-16, RD-17, RD-19) are recorded in the repository. None is outstanding, and round 4 raises none. |
| 13 | Independent review findings | Pass | [Review-findings tracker](review-findings-tracker.md), run IR-001 (Processed). Every finding has a disposition. IR-001-F01 was Closed after verification passed. IR-001-G01 was Closed on the user's confirmation of no action. No finding is Approved for correction and unverified. IR-001-C01 and C02 were re-evaluated against the business acceptance (BA); their deferrals were approved by the user on 2026-12-01 and both are Deferred. IR-001-C03 is awaiting client decision, kept visible with no further clarification sought in this lab. No finding is Proposed or awaiting approval. The tracker is finalized for the requirements phase. *Earlier (2026-12-01):* "IR-001-C01 and C02 … now carry proposed dispositions awaiting the user's approval." None is now judged Blocking or Potentially blocking, so none is listed in §8. *Earlier (2026-12-01):* IR-001-C01, Potentially blocking, was listed in §8. |

## 8. Blockers to the next maturity state

Next state: **None**. Accepted for solution assessment is the final maturity state of this workflow. No blockers.

Open items continue into later activities (§5). IR-001-C01, C02 and C03 stay visible in the [review-findings tracker](review-findings-tracker.md). Maya Shah states they are not conditions of business acceptance (AD-35). Business acceptance "does not permanently freeze requirements. Later design discoveries may cause requirements to change" ([Requirements Readiness Standard](../../../enterprise-inputs/standards/requirements-readiness-standard.md)). If acceptance-relevant content changes materially, the acceptance does not carry over automatically.

*Superseded 2026-12-01 (cause: RD-21 answered; IR-001 re-evaluated against BA):* "Next state: Accepted for solution assessment." Blocker rows: "Business acceptance is not yet recorded in the change folder, covering the current content | RD-21 | Maya Shah"; "Possibly: the existing-card outcome in the damaged scenario … | IR-001-C01 … | Maya Shah …". Earlier superseded text in this section, retained:

> Next state: **Accepted for solution assessment**.
>
> | Blocker | RD item | Who must act |
> |---|---|---|
> | Business acceptance is not yet recorded in the change folder, covering the current content | RD-21 | Maya Shah (accountable business/product owner) |
> | Possibly: the existing-card outcome in the damaged scenario, and what the customer understands before confirming, are stated permissively (BR-04, F01-S01-AC7, AC11, FAC-3) | IR-001-C01 (review finding; Awaiting client decision; further clarification deferred by user direction 2026-12-01) | Maya Shah (accountable business/product owner); Sofia Bennett for servicing input within her authority |
>
> IR-001-C01 does not prevent the business review (user workflow decision, 2026-12-01). It is listed here because it may prevent acceptance. IR-001-C02 (Maya Shah) and IR-001-C03 (Client Delivery Lead, holder not established) are Non-blocking. Their clarification is deferred for this lab by user direction, and they remain open and visible in the [review-findings tracker](review-findings-tracker.md). Business acceptance (RD-21) is not being requested in this pass. RD-08, RD-09, RD-15 and RD-20 are Non-blocking and do not prevent the transition. The Client Delivery Lead expects the change to proceed to independent requirements review (AD-33). Client evidence does not say whether acceptance is sought before or after that review; the user decides.
>
> *Superseded 2026-12-01 (cause: round-4 responses):* "Next state: Ready for business review." Blocker rows: "Possibly: the confirmation's required business-level next steps are not identified … | RD-18 | Maya Shah"; "Possibly: ownership is not known for resolving RD-08 and the RD-15 channel input | RD-19 | Daniel Mercer (Delivery Lead)".

## 9. Recommended upstream corrections

| RD item | Client artifact | Recommended correction | Recorded in repository? |
|---|---|---|---|
| RD-04 | [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md) | Record the refined exclusions in "Out of scope" | Yes (2026-11-30) |
| RD-07 | [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md) | Record assigned participants | Yes (2026-11-30) |
| RD-05 | [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md) | Add the required "Business rationale" field, confirmed by Maya Shah | Yes (2026-11-30) |
| RD-14 | [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md) | Record the RD-06 constraints in "Known assumptions / constraints" | Yes (2026-11-30) |
| RD-12 | [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md) | Record the named SME | Yes (2026-11-30) |
| RD-16 | [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md) | Add the RD-10 scope boundaries to "Out of scope"; update "Open items" | Yes (2026-11-30). *Previously: No.* |
| RD-17 | [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md) | Add the address-change exclusion to "Out of scope" | Yes (2026-11-30) |
| RD-19 | [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md) | Record the participation for subsequent activities | Yes (2026-12-01) |

No upstream correction is outstanding. The intake "Open items" field already covers RD-20 ("Detailed customer-experience treatment … remain[s] subject to progressive refinement"). *Superseded 2026-12-01:* "If RD-19 names owners, they should be recorded in discovery-participants.md (see RD-19)."

## 10. History

- 2026-11-30: Assessment created. Workflow status: Awaiting client input (RD-01 to RD-04 Blocking; RD-06, RD-07 Potentially blocking). Feature and F01-S01 at Discovery draft.
- 2026-11-30: Round-1 responses incorporated ([discovery-responses-round-1.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md)).
  - Feature and F01-S01 moved from Discovery draft to In elaboration.
  - *Superseded* workflow status: "Awaiting client input. Blocking: RD-01, RD-02, RD-03, RD-04. Potentially blocking: RD-06, RD-07." Now: Awaiting client input, with RD-10, RD-11 and RD-12 Blocking and RD-13 and RD-14 Potentially blocking.
  - *Superseded* audience: "Not defined in client guidance. The client names an audience only for intake-readiness assessments." It is now set by CC for this change.
  - Criterion changes:
    - Scope and exclusions: Not yet supported → Supported.
    - Populations: Partly → Supported.
    - Scope changes captured upstream: Not applicable → Supported.
    - Business rules: Not yet → Partly supported.
    - Exception behaviours: Not yet → Partly supported.
    - Intake consistency: Supported → Partly supported (RD-14).
  - Next maturity state changed from In elaboration to Ready for business review.
- 2026-11-30: Round-2 responses incorporated ([discovery-responses-round-2.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md)) with the CC round-2 readiness interpretation.
  - RD-05, RD-10, RD-11, RD-12 and RD-14 answered. RD-13 kept Open: the response states that it "does not state which role made these decisions".
  - *Superseded* workflow status: "Awaiting client input. Blocking: RD-10, RD-11, RD-12. Potentially blocking: RD-13, RD-14." Now: Awaiting client input. Blocking: none. Potentially blocking: RD-13, RD-17.
  - Feature and F01-S01 stay In elaboration.
  - Criterion changes:
    - Business rules: Partly → Supported.
    - Intake consistency: Partly → Supported.
    - Unknowns (no unresolved requirement preventing assessment): Not yet → Partly supported.
    - Others unchanged; their notes were updated.
  - *Superseded* §2.2 SME: "A debit-card servicing SME is required; no named individual yet." Now Sofia Bennett.
  - *Superseded* §5 row: "RD-05 | Business rationale in the intake record | Intake record maintenance". Now resolved.
  - Added: AD-13 to AD-21; round-3 items RD-15 (carried), RD-16 and RD-17.
- 2026-11-30: Round-3 responses incorporated ([discovery-responses-round-3.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md)) with the CC round-3 readiness interpretation.
  - RD-13, RD-16 and RD-17 answered. Maya Shah is recorded as deciding RD-13, RD-17, the lost/stolen invariant and the address-change boundary.
  - *Superseded* workflow status: "Awaiting client input. Blocking: none. Potentially blocking: RD-13, RD-17." Now: Awaiting client input. Blocking: none. Potentially blocking: RD-18, RD-19.
  - Feature and F01-S01 stay In elaboration.
  - Criterion changes:
    - Significant behaviours: Partly → Supported.
    - Exception behaviours: Partly → Supported.
    - Unknowns (no unresolved requirement preventing assessment): Partly → Supported.
    - Acceptance criteria sufficient: stays Partly supported; now depends on RD-18 instead of RD-13 and RD-17.
    - Ownership: stays Partly supported; RD-16 resolved; raised as RD-19.
  - *Superseded* §4 rows: RD-13 (confirmation of the further exception behaviour or its deciding role) and RD-17 (customer inputs and confirmation content). Both decided.
  - *Superseded* §5 row: "RD-16 | Intake 'Out of scope' and 'Open items' maintenance | Upstream artifact maintenance". Now recorded upstream.
  - *Superseded* §8 rows: RD-13 and RD-17 blockers.
  - Added: AD-22 to AD-29; source DR3; round-4 items RD-18 and RD-19.
- 2026-12-01: Round-4 responses incorporated ([discovery-responses-round-4.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md)) with the CC round-4 readiness position.
  - RD-18 answered: decided by Maya Shah. RD-19 answered: provided by the Client Delivery Lead.
  - *Superseded* workflow status: "Awaiting client input. Blocking: none. Potentially blocking: RD-18, RD-19." Now: Ready for business review: stopping for user decision.
  - Feature and F01-S01 moved from In elaboration to Ready for business review. *Superseded* next maturity state: "Ready for business review". Now: Accepted for solution assessment.
  - Criterion changes:
    - Acceptance criteria sufficient: Partly → Supported.
    - Ownership: Partly → Supported.
    - Business acceptance: stays Not yet supported; now raised as RD-21.
    - Others unchanged; their notes were updated.
  - *Superseded* business acceptance: "Not yet provided". Now: Not yet provided (RD-21 raised to Maya Shah).
  - Added: AD-30 to AD-33; source DR4; round-5 items RD-20 (Non-blocking, carried) and RD-21 (business acceptance); RD-19 upstream row in §9.
- 2026-12-01: Independent review IR-001 findings processed under the user's approvals ([review-findings-tracker.md](review-findings-tracker.md)). No client evidence changed.
  - IR-001-F01 corrected in the discovery log (RD-13) and verified. Check 11: Pass → Defect fixed.
  - Check 13 added: Pass.
  - Checks 1 and 6: Pass → Open. The unassigned work-management identifiers link no discovery item (IR-001-C03).
  - Check 10: Pass → Open. Maturity is under reconsideration because of IR-001-C01 (Potentially blocking) and checks 1 and 6. Feature and F01-S01 maturity are not changed in this pass.
  - Criterion "Stories contain acceptance criteria sufficient …": stays Supported, now marked challenged by IR-001-C01.
  - *Superseded* workflow status suffix: "No Potentially blocking item is open." §8 adds an IR-001-C01 row.
- 2026-12-01: The maturity reconsideration was resolved by the user's workflow decision (user instruction in session; not client evidence). No client evidence changed, and no business requirement changed.
  - Feature and F01-S01 stay at Ready for business review.
  - Checks 1, 6 and 10: Open → Pass, under that decision (see the §7 notes).
  - IR-001-C01 is carried into the business review as a significant open finding that may prevent acceptance.
  - IR-001-C02 and C03 stay open, with clarification deferred for this lab.
  - RD-21 stays the blocker to Accepted for solution assessment.
  - *Superseded* workflow status and maturity text: "under reconsideration".
- 2026-12-01: Business acceptance incorporated ([business-acceptance.md](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md)).
  - RD-21 answered: decided by Maya Shah, accountable business/product owner. Authority and coverage are verified (see the RD-21 entry in the discovery log).
  - Feature and F01-S01 moved from Ready for business review to Accepted for solution assessment.
  - *Superseded* workflow status: "Ready for business review: stopping for user decision …". Now: Accepted: elaboration complete for this maturity.
  - *Superseded* next maturity state: "Accepted for solution assessment". Now: None.
  - Criterion change: Business acceptance, Not yet supported → Supported.
  - §4 RD-21 row superseded. §8 has no blockers.
  - Added: source BA; AD-34, AD-35.
  - IR-001-C01, C02 and C03 were re-evaluated against BA in the review-findings tracker. Proposed dispositions for C01 and C02 await the user's approval.
  - No business requirement, rule or acceptance criterion changed.
- 2026-12-01: Review-findings tracker finalized for the requirements phase (user instruction in session naming IR-001-C01, C02, C03; a workflow authorization, not client evidence). No client evidence changed.
  - IR-001-C01 deferral approved (visible refinement consideration) and IR-001-C02 deferral to solution assessment approved, both resting on BA. Both now Deferred.
  - IR-001-C03 unchanged: Awaiting client decision, visible.
  - §6 and check 13 updated to match. Workflow status, maturity, criteria and §8 unchanged. No business requirement, rule or acceptance criterion changed.
