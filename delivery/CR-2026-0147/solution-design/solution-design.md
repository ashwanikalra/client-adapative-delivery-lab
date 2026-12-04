# Solution Design (Provisional): CR-2026-0147 — Enable customers to request replacement of an existing debit card through digital banking

> Provisional working draft prepared by the target-state-solution-design workflow for the design
> owner and the client's architecture-review process. Not reviewed, not approved, not endorsed by
> the design owner and not control-assessed unless section 23 records client evidence of it.
> Proposed decisions are proposals.

**Classification:** Moderate digital-channel enhancement ([intake-record.md — Initial change classification](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); rationale in [client-clarifications.md](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#initial-classification-rationale))
**Governing template:** [solution-design-template.md](../../../enterprise-inputs/templates/solution-design-template.md) (applicability: "established for Moderate digital-channel enhancements"; confirmed for this change by the Client Delivery Lead in [solution-assessment-start.md](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-start.md))
**Readiness (working):** Ready for architecture review with stated conditions — see [solution-readiness.md](solution-readiness.md)
**Open items:** see [solution-open-items.md](solution-open-items.md) · clarification cycle: Revision completed 2026-12-04
**Last updated:** 2026-12-04

All keys (REF, DRV, SCON, SASM, AD, TCMP, TIF, TR, RSK, SOI, XA) are workflow keys, not client identifiers. CMP, IF, CON, ASM, RIM and CSG keys are those of the [current-state assessment](../current-state/current-state-assessment.md). CS-01 to CS-06 are client gap IDs and are kept exactly. Requirement keys (F01, FB, BR, F01-S01-ACn), discovery keys (RD-nn) and review keys (IR-001-…) are delivery workflow keys from earlier activities. The client has accepted workflow keys for traceability in this file-based exercise and asked that no external work-management IDs be invented ([REF-10](#22-supporting-references)). The client uses SOI-01 to SOI-04 as given in [REF-32](#22-supporting-references); they remain workflow keys.

> The labels, statuses, dispositions and readiness terms below are owned by the target-state-solution-design workflow. They are not client-defined policy or terminology.

Statement labels: `[Requirement: key]` accepted business requirement; `[Fact: REF-nn]` current-state fact resting on a client source; `[Constraint: CON-nn | SCON-nn]`; `[Assumption: SASM-nn]`; `[Proposed: AD-nn]` the workflow's recommendation for the design owner; `[Open: SOI-nn]`; `[Conditional: SOI-nn]` a design element that depends on an open item. Component impacts: *Reused unchanged*, *Modified*, *New*, *Unresolved*. Interface impacts: *Reused*, *Enhanced*, *New*, *Unresolved*.

## 1. Document control

| Field | Value |
|---|---|
| Change reference | CR-2026-0147 ([intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)) |
| Design owner | Aisha Rahman, Solution Architect, Digital Banking ([REF-11](#22-supporting-references)) |
| Version | Workflow draft 0.2 (workflow draft number, not a client version) |
| Status | Provisional — not reviewed. Prepared by the workflow; Aisha Rahman's position on its contents is not recorded. |
| Review history | None recorded |
| Approvals | None recorded |

## 2. Executive / solution summary

CR-2026-0147 adds a debit-card replacement journey for damaged, lost and stolen cards to the existing authenticated digital-banking experience [Requirement: [FB-01](../requirements/feature.md#high-level-functional-requirements)]. Replacement exists today only as an assisted-servicing capability. Its four servicing operations are implemented on the Debit Card Management Platform behind the Card Servicing API, and only approved servicing consumers can use them [Fact: REF-13]. The platform supports these operations for this change without a new core replacement capability. They can be reused through the existing servicing interface, subject to consumer-facing contract and authorization changes. The client records this as "technical reuse feasibility", not approval of a target design [Fact: REF-32].

**Proposed approach.** The approach reuses the platform's existing replacement operations rather than rebuilding them:

- The Card Servicing API gains a digital-consumer contract and authorization arrangement for those operations, and the Experience API becomes an approved consumer of it (AD-01).
- The Experience API orchestrates the journey. It translates the four servicing outcome categories into customer-safe outcomes, so staff-oriented information never reaches the channel (AD-02).
- It asks the platform for eligibility before the customer reviews the request (AD-03).
- It reports "successfully submitted" only when the platform returns Accepted within the initiating interaction. For lost/stolen, Accepted guarantees the existing card is already unusable (AD-04).
- When a lost/stolen request is not accepted, the journey reads the card's authoritative status over the existing card inquiry. It tells the customer the card can no longer be used only where that status is confirmed, and otherwise presents neither status as confirmed. It also refers the case to Card Servicing Operations for the follow-up such cases require (AD-05).
- An additional-verification point sits before submission. Formal control assessment determines whether it is used for each scenario (AD-06).
- The delivery destination comes from the authoritative maintained address (AD-07).

Card status, eligibility and fulfillment remain with their current systems of record. Assisted servicing is unchanged.

**Main open conditions for architecture review:**
- formal control assessment, and the agreement of the architecture reviewers and control functions that the verification determination will not require fundamental redesign. That agreement "has not yet been granted" (SOI-04, SOI-09, CS-05);
- the Digital Banking path to the maintained address, to be settled before approval (SOI-05, CSG-001);
- the mechanism for referring digital-originated exception cases to Card Servicing Operations (SOI-10, CS-02);
- the authority that approves digital-consumer access to the replacement operations (SOI-07).

Detailed contract, outcome information and recovery handling are carried into detailed interface design, where the client places them.

## 3. Business context and objectives

Carried forward from the accepted package by key, without reinterpretation.

- **Problem and objective:** customers have limited self-service options for replacing a debit card. The objective is to let more customers complete an eligible replacement request digitally without assisted servicing, while assisted service is kept for situations that cannot be completed digitally [Requirement: [F01 — Business context, Feature objective](../requirements/feature.md#business-context--problem)]. No success indicator or measurable target is recorded, and none is assumed.
- **Accepted package:** feature F01 and story F01-S01 with acceptance criteria AC1, AC2, AC4, AC5 and AC7 to AC17 ([feature.md](../requirements/feature.md), [user-stories.md](../requirements/user-stories.md)). Maya Shah, accountable business/product owner, accepted the package as sufficient for solution assessment. She later accepted the SOI-03 refinement, which added AC16 and AC17, and confirmed that "the CR-2026-0147 requirements package retains business acceptance". Her acceptance is not architecture, control, UX or solution-design approval [Fact: REF-09]. Elena Park verified the AC16 and AC17 business content [Fact: REF-33].
- **Business authority for design-driven changes:** Maya Shah [Fact: REF-10]. Requirements are authoritative for business intent [Constraint: SCON-03].
- **Positions bearing on design:**
  - The lost/stolen invariant [Requirement: [BR-04](../requirements/feature.md#business-rules)].
  - For requirements purposes, "successfully submitted" and "accepted" describe the same business boundary, and the internal sequence is not decomposed [Requirement: BR-04, note]. Maya Shah places "any later distinction among receipt, validation, acceptance or processing" in subsequent solution work [Fact: REF-09 — C02]. Section 7 and AD-04 address this.
  - The lost/stolen partial-failure customer outcomes [Requirement: [F01-S01-AC16, AC17](../requirements/user-stories.md#acceptance-criteria)]. They refine the accepted requirements "but [do] not change the accepted business scope" [Fact: REF-32 — Maya Shah]. Section 7 and AD-05 address them.
- **Deferred items carried in:**
  - RD-08: additional impacted systems; this design contributes (XA-05).
  - RD-09: control implications (SOI-04).
  - RD-15: exact assisted channel, wording and presentation.
  - RD-20: later-identified next steps.
  - IR-001-C01: damaged-card wording (XA-02, SOI-08).
  - IR-001-C02: submission versus acceptance (AD-04, XA-04).
  - IR-001-C03: identifiers; no design consequence.
  - IR-001-D01 to D03: domain observations with no architecture consequence identified ([review-findings-tracker.md](../requirements/review-findings-tracker.md)).

## 4. Scope and exclusions

**Solution scope:** the digital replacement journey for the three supported scenarios [Requirement: BR-01]. It covers:
- card and reason selection, eligibility, and review with existing-card treatment and delivery destination;
- submission, confirmation, and the "could not be completed digitally" outcomes, including the lost/stolen partial-failure outcomes;
- referral of digital-originated lost/stolen exception cases to existing operational follow-up;
- the enterprise integration changes needed to reach the existing replacement servicing operations.

**Exclusions as established** [Requirement: [F01 — Out of scope](../requirements/feature.md#out-of-scope)]: new-card applications; credit cards; expiry/renewal; business-banking debit cards; temporary suspension; card location; status-only lost/stolen reporting; address change within the journey; new or redefined card products.

**Solution-level exclusions (proposed):**
- No change to the assisted-servicing application (CMP-08) or its path (IF-08).
- No change to fulfillment (CMP-05, IF-05).
- No new core replacement capability on the platform [Fact: REF-32].
- No change to Card Servicing Operations' handling of exception cases. Only the referral of digital-originated cases into it is in scope (TIF-03).
- No authoritative copy of card status, eligibility or fulfillment status in Digital Banking [Constraint: CON-01].
- Fulfillment status and delivery timeframe are not presented, because the requirements call for neither [Requirement: [F01-S01-AC12](../requirements/user-stories.md#acceptance-criteria)].

**Material difference from accepted business scope:** none proposed. Two requirement tensions remain recorded without changing scope: XA-02 (damaged-card disclosure) and XA-04 (submission boundary). XA-03 (lost/stolen partial failure) is resolved by AC16 and AC17.

## 5. Requirements and traceability

Trace: CR-2026-0147 → F01 → F01-S01 → acceptance criteria → solution elements. Acceptance criteria are grouped, not copied. Diagram journeys J1 and J2 are in [target-interaction-diagram.md](target-interaction-diagram.md).

| TR | Requirement reference | Realized by | Governing AD | Open item |
|---|---|---|---|---|
| TR-01 | Card and reason identification: [FB-01](../requirements/feature.md#high-level-functional-requirements), [FB-04](../requirements/feature.md#high-level-functional-requirements), [AC2, AC5](../requirements/user-stories.md#acceptance-criteria) | CMP-01, IF-01 (existing card information), CMP-02, IF-02 (existing card inquiry), CMP-03, IF-03, CMP-04; J1 | AD-02 | None |
| TR-02 | Eligibility, routing without bypass: [BR-02](../requirements/feature.md#business-rules), [AC9, AC10](../requirements/user-stories.md#acceptance-criteria) | CMP-02, IF-02 (enhanced: eligibility assessment), CMP-03, IF-03, CMP-04; J1 | AD-01, AD-03 | SOI-04 (digital-consumer authorization conditions) |
| TR-03 | Review before submission: [FB-04](../requirements/feature.md#high-level-functional-requirements), [BR-05](../requirements/feature.md#business-rules) pre-submission content, [AC11](../requirements/user-stories.md#acceptance-criteria) | CMP-01, CMP-02, TIF-01 or existing path → CMP-06 (destination); eligibility response (existing-card treatment); J1 | AD-03, AD-07 | SOI-08 (damaged-card disclosure), SOI-05; XA-02 |
| TR-04 | Successful-submission confirmation: [FB-02](../requirements/feature.md#high-level-functional-requirements), [BR-05](../requirements/feature.md#business-rules) confirmation content, [AC1, AC12](../requirements/user-stories.md#acceptance-criteria) | CMP-01, CMP-02, IF-02 (enhanced: replacement operation), CMP-03, IF-03, CMP-04; IF-05 → CMP-05 (fulfillment, reused); J2 | AD-04 | None |
| TR-05 | Damaged existing-card treatment: [FB-05](../requirements/feature.md#high-level-functional-requirements), [BR-04](../requirements/feature.md#business-rules), [AC7](../requirements/user-stories.md#acceptance-criteria) | CMP-04 (damaged-card replacement operation, reused); J2 | AD-01 | SOI-08; XA-02 |
| TR-06 | Lost/stolen invariant: [BR-04](../requirements/feature.md#business-rules), [AC8, AC15](../requirements/user-stories.md#acceptance-criteria) | CMP-04 (lost/stolen replacement operation and its acceptance guarantee, reused), CMP-02 outcome translation, CMP-01; J2 | AD-04, AD-05 | None |
| TR-07 | Could not be completed digitally: [FB-03](../requirements/feature.md#high-level-functional-requirements), [BR-03](../requirements/feature.md#business-rules), [AC4, AC10, AC13](../requirements/user-stories.md#acceptance-criteria) | CMP-02 (customer-safe outcome translation), CMP-01 (guidance to assisted servicing); J1, J2 | AD-02, AD-04 | None (outcome contract detail carried to detailed interface design, CSG-004) |
| TR-08 | Prompt assisted service for lost/stolen; lost/stolen partial-failure outcome: [BR-03](../requirements/feature.md#business-rules), [AC14, AC16](../requirements/user-stories.md#acceptance-criteria) | CMP-01, CMP-02; TIF-03 → Card Servicing Operations (exception referral); assisted servicing as destination (CMP-08, unchanged); J2 | AD-05 | SOI-10 |
| TR-09 | Authenticated customer; lost and stolen not assumed to share control requirements: [BR-02](../requirements/feature.md#business-rules) first condition, [BR-01](../requirements/feature.md#business-rules) | CMP-07, IF-07 (reused), TIF-02 (conditional verification), CMP-02 (identity and servicing authorization context to servicing); J1, J2 | AD-06 | SOI-04, SOI-09 |
| TR-10 | Human-assisted servicing remains available: [F01 — Scope](../requirements/feature.md#scope), [Constraint: CON-08] | CMP-08, IF-08, IF-03 (reused unchanged) | AD-01 | None |
| TR-11 | Existing-card status after a lost/stolen partial failure: [AC17](../requirements/user-stories.md#acceptance-criteria) | CMP-02, IF-02 (existing card inquiry after a non-Accepted outcome), CMP-03, IF-03, CMP-04 (authoritative status), CMP-01; J2 | AD-05 | SOI-11 |

Every story in the package (F01-S01) appears. Requirements with no architectural consequence: the exclusions in section 4; the exact assisted channel, wording and presentation (RD-15, later UX activity); later-identified confirmation next steps (RD-20; CS-04 becomes relevant only if one needs fulfillment status).

## 6. Current-state context

Summary of what shapes the design. Inventories, flows and gap register are in the current-state artifacts, refreshed 2026-12-04 with [REF-32](#22-supporting-references), and are not restated: [assessment](../current-state/current-state-assessment.md), [components](../current-state/current-state-components.md), [interfaces](../current-state/current-state-interfaces.md), [context diagram](../current-state/current-state-context-diagram.md), [flow diagram](../current-state/current-state-flow-diagram.md), [readiness](../current-state/current-state-readiness.md).

- No end-to-end digital replacement journey exists, and replacement today is primarily assisted [Fact: REF-12]. Digital Banking displays the customer's debit cards through CMP-01 → CMP-02 → CMP-03 → CMP-04 (IF-01 to IF-03), synchronously [Fact: REF-12].
- The platform (CMP-04) is the system of record for card status and, with established servicing processes, for restrictions [Constraint: CON-01] [Constraint: CON-02]. It supports four replacement operations: eligibility assessment, damaged-card replacement, lost/stolen-card replacement and replacement request inquiry. These are implemented behind the Card Servicing API (CMP-03) and available only to the assisted-servicing application (CMP-08, IF-08) [Fact: REF-13] [Constraint: CON-09].
- **Required servicing context.** The operations require customer identity, card identity, replacement reason, servicing authorization context, servicing origin, and delivery information "obtained through the established servicing process" [Fact: REF-32] (SOI-01 authorities collectively). The operations "do not inherently require a human employee to initiate replacement". However, the current consumer contract and authorization arrangements "were established for assisted-servicing applications" and "are not currently sufficient for Digital Banking consumption" [Fact: REF-32] (Owen Clarke).
- **What Digital Banking can supply.** It can provide authenticated customer identity, the selected card, the customer-selected reason and an identifiable digital-channel origin. The digital session "does not, by itself, establish that the consumer has been approved to perform replacement servicing" [Fact: REF-32]. This is stated under the SOI-01 authorities; no Digital Banking representative is named.
- **Reuse.** The platform supports the replacement operations "without requiring a new core replacement capability" [Fact: REF-32] (Victor Chen). The capability "can be reused through the existing enterprise servicing interface, subject to the necessary consumer-facing contract and authorization changes". This is "technical reuse feasibility" and "does not constitute approval of a particular target design" [Fact: REF-32].
- **Acceptance timing.** The replacement operation returns Accepted "during the initiating servicing interaction"; physical fulfillment remains asynchronous. For lost/stolen, Accepted guarantees the card has been made unusable [Fact: REF-32] (Victor Chen).
- **Outcomes.** The four outcome categories (Accepted, Eligibility restriction, Validation failure, Technical failure) "can be made available as distinct outcomes to an appropriately authorized digital consumer". The precise consumer contract and permitted supporting information are not finalized [Fact: REF-32] (Owen Clarke). Some outcome information in the existing model is meant for trained staff [Fact: REF-13].
- **Lost/stolen partial failure.**
  - A non-Accepted outcome does not guarantee the card is still usable. Where the card-status change succeeds but acceptance fails, "the card remains unusable and the case requires operational follow-up" [Fact: REF-32] (Victor Chen).
  - The final card status cannot be reliably determined from the replacement outcome alone, and the authoritative status remains with the platform [Fact: REF-32] (SOI-02 authorities).
  - Replacement-request inquiry can establish the state of a request that was recorded and is identifiable. It "is not sufficient to resolve every uncertain lost/stolen replacement outcome" [Fact: REF-32] (Owen Clarke and Victor Chen).
- **Operational follow-up.** The assisted-servicing process refers such cases to Card Servicing Operations for investigation and follow-up [Fact: REF-32] (SOI-02 authorities). Sofia Bennett confirms that the existing operational process supports escalation to Card Servicing Operations [Fact: REF-32]. REF-32 also states that Sofia Bennett's organization owns the business-operational handling of these cases. That statement sits under the SOI-02 technical authorities, not in her own input, so it is recorded as stated and is not used to assign ownership.
- **Delivery address.** Customer Profile Service (CMP-06) is authoritative for the maintained address [Constraint: CON-03]. The existing servicing process obtains it synchronously (IF-06); the calling component and any Digital Banking path to it are not established [Fact: REF-12]. The replacement operation does not require the customer to enter a new address [Fact: REF-32].
- **Identity and controls.** The authenticated customer/session context is available to the Experience API, and an existing identity framework supports additional verification for selected sensitive activities [Fact: REF-13]. Preliminary control-function guidance, which is not formal approval, has two parts:
  - the design need not assume additional verification is mandatory for every scenario, and must not assume the session is sufficient for all of them;
  - no established control inherently prohibits the approach [Fact: REF-32].
- Card Platform and Card Fulfillment have production monitoring and support ownership. Digital Banking has none for this journey [Fact: REF-12].

### 6.1 Current-state gap dispositions

Design dispositions of the current-state gap register ([assessment §8](../current-state/current-state-assessment.md#8-current-state-evidence-gaps); triage in [readiness §3](../current-state/current-state-readiness.md#3-gap-triage), refreshed 2026-12-04). No gap is treated as closed beyond its status in the register. Every disposition now agrees with the current-state triage.

| Gap | Current-state triage | Design disposition | Detail |
|---|---|---|---|
| CS-01 | May continue into a later activity | **Later activity** | REF-32 SOI-01 answers the architecture-shaping parts (AD-01, AD-03 and AD-04 no longer hold on it): the required servicing context, reuse without new core platform capability, and Accepted returned in-session. The detailed contract and authorization changes "remain for subsequent design", which is detailed interface design. This includes whether CMP-02 supplies delivery information or the servicing process obtains it. The authorization element is carried by CS-05. |
| CS-02 | May continue into a later activity | **Later activity** | REF-32 SOI-02 confirms the partial-failure consequence and the referral of such cases to Card Servicing Operations. AD-05 is shaped by it and is no longer held. Remaining for detailed interface design and detailed operational procedures: recovery and reconciliation interaction details, intermediate statuses, and the operational integration for exception referral. These "should not be invented" [Constraint: SCON-02]. The referral mechanism is tracked for architecture review as SOI-10, because the readiness standard expects failure handling to be understood before approval. |
| CS-03 | May continue into a later activity | **Later activity** | Detailed interface design and RD-15 refinement. The design routes every eligibility restriction to assisted servicing without distinguishing restriction types, which BR-03 does not require. |
| CS-04 | May continue into a later activity | **Later activity** | RD-20 later servicing/UX work and detailed interface design. No fulfillment status is used. |
| CS-05 | Resolve before dependent decision | **Holds decision** — AD-06; authorization element of AD-01 | Formal determination of authentication per scenario, authorization conditions for the digital consumer, audit, security and privacy is outstanding (REF-32 SOI-04). AD-06/B preserves the ability to satisfy any verification outcome, which is the condition REF-32 sets [Constraint: SCON-04]. The verification requirement may stay conditional at architecture review only if reviewers and control functions agree its determination will not require fundamental redesign; that agreement "has not yet been granted". SOI-04 (control assessment); SOI-09. |
| CS-06 | May continue into a later activity | **Later activity** | Servicing input and UX refinement under RD-15. The design shows the maintained address and does not change it. Rules for an unsuitable or unavailable maintained address "remain a servicing consideration" [Fact: REF-32]. |
| CSG-001 | May continue into a later activity (before approval) | **Holds decision** — AD-07 | Whether an existing Digital Banking path to the maintained address exists decides between reusing it and introducing TIF-01. The authoritative source is unaffected. SOI-05. |
| CSG-002 | May continue into a later activity | **Later activity** | Detailed interface design, and control assessment where SOI-04 needs it. |
| CSG-003 | May continue into a later activity | **Later activity** | Dependency and ownership identification. No change to CMP-08 is proposed. The referral (TIF-03) targets Card Servicing Operations as REF-32 names it. Whether its mechanism involves the assisted-servicing application is part of SOI-10. |
| CSG-004 | May continue into a later activity | **Later activity** | REF-32 SOI-02 answers the architecture-shaping parts: the outcome categories are available to an authorized digital consumer, the final status cannot be taken from the outcome alone, and inquiry is insufficient for every uncertain case. Remaining for detailed interface design: the consumer-facing outcome contract, permitted supporting information (with privacy and security aspects under SOI-04) and detailed uncertain-outcome handling, including whether AD-04/C is adopted. |
| CSG-005 | Resolved 2026-12-03 | **Clarified for design** | Resolved by Maya Shah's decision (REF-32 SOI-03), carried into the accepted package as AC16 and AC17 (REF-09, REF-22). The current-state register shows it Resolved. The technical means is AD-05. |

No gap is dispositioned *Could invalidate*. CS-05 is the only gap whose current-state T1 is "Unclear". The design's view is that it holds AD-06 without threatening the architecture's shape, for two reasons (technical reasoning). First, the preliminary guidance found no established control that inherently prohibits the approach [Fact: REF-32]. Second, the plausible outcomes (verification per scenario, authorization conditions on the digital consumer, audit and privacy treatment) each land within CMP-01, CMP-02, CMP-03 and CMP-07 as structured. The client makes this view subject to the agreement in SOI-09, which this design cannot supply.

## 7. Proposed solution

All content in this section is proposed unless labelled otherwise.

### 7.1 Architectural drivers

| DRV | Driver | Basis |
|---|---|---|
| DRV-01 | An eligible customer completes a damaged, lost or stolen replacement request within the existing authenticated digital-banking experience, without assisted servicing | [Requirement: FB-01], [Requirement: FAC-1](../requirements/feature.md#feature-acceptance-conditions), [Requirement: BR-01] |
| DRV-02 | Card status and servicing restrictions stay authoritative in the card-servicing environment; the channel neither holds authoritative status nor duplicates eligibility rules | [Constraint: CON-01], [Constraint: CON-02], [Requirement: BR-02], [Requirement: AC10] |
| DRV-03 | Lost/stolen: accepted means the card is unusable, never shown as accepted while usable; a non-Accepted outcome does not guarantee the card is usable | [Requirement: BR-04], [Requirement: AC8, AC15], [Fact: REF-13], [Fact: REF-32] |
| DRV-04 | Truthful, customer-safe outcomes: no "submitted" unless it succeeded; no internal or technical detail exposed; prompt assisted service for lost/stolen | [Requirement: BR-03], [Requirement: AC4, AC13, AC14, AC16], [Fact: REF-13] (staff-oriented outcome information) |
| DRV-05 | Replacement operations exist and need no new core capability, but are restricted to approved servicing consumers. Their contract and authorization arrangements were built for assisted servicing, and the digital session does not by itself supply the servicing authorization context | [Constraint: CON-09], [Constraint: CON-06], [Fact: REF-13], [Fact: REF-32] |
| DRV-06 | Existing organizational control expectations apply. Scenario-specific sufficiency is not formally assessed, the session is not to be assumed sufficient for all scenarios, and the design must preserve the ability to meet whatever verification is required | [Constraint: SCON-01], [Constraint: SCON-04], [Fact: REF-13], [Fact: REF-32], [Requirement: BR-01] |
| DRV-07 | Delivery destination comes from the authoritative maintained address; no address change in the journey | [Constraint: CON-03], [Requirement: BR-05], [Requirement: F01 — Out of scope] |
| DRV-08 | Assisted servicing remains available and unchanged in role; existing products and servicing model | [Constraint: CON-08], [Constraint: CON-07] |
| DRV-09 | Digital Banking reaches card capabilities through the Experience API layer; fulfillment is asynchronous downstream | [Constraint: CON-05], [Constraint: CON-04] |
| DRV-10 | A lost/stolen partial failure leaves the card unusable and requires operational follow-up. Its final status cannot be read from the replacement outcome alone, and the customer is told it is unusable only where that is confirmed | [Fact: REF-32], [Requirement: AC16, AC17] |

### 7.2 Target behaviour, end to end

Diagrams: [target-context-diagram.md](target-context-diagram.md), [target-interaction-diagram.md](target-interaction-diagram.md).

**J1 — Start, eligibility and review.**
1. The customer, already authenticated (IF-07, reused), starts the journey in the Digital Banking Channel (CMP-01).
2. The customer selects one of their debit cards. Card information comes over the existing inquiry path (IF-01 → IF-02 → IF-03) as today.
3. The customer selects damaged, lost or stolen.
4. The channel asks the Experience API (CMP-02) for eligibility. CMP-02 calls the platform's replacement eligibility assessment through the Card Servicing API digital-consumer contract (IF-02 enhanced → IF-03). It supplies the servicing context: customer identity, card, reason, digital-channel origin, and the servicing authorization context established under the consumer authorization arrangement [Proposed: AD-01, AD-03]. The authorization conditions are for formal determination [Open: SOI-04].
5. If the outcome is an eligibility restriction or validation failure, CMP-02 translates it into a customer-safe "cannot be completed digitally" outcome, and the channel gives next-step guidance to assisted servicing [Proposed: AD-02].
6. If the card is eligible, CMP-02 obtains the delivery destination from the maintained address, which is authoritative in CMP-06 [Proposed: AD-07] [Conditional: SOI-05].
7. The channel presents the review: card, reason, existing-card treatment for the reason, and delivery destination. For damaged cards, whether a servicing condition would disable the card depends on what eligibility assessment can indicate [Open: SOI-08].
8. For lost and stolen, an additional-verification point sits before submission. Formal control assessment sets whether it is used for each scenario [Proposed: AD-06] [Conditional: SOI-04].

**J2 — Submission and outcome.**
1. The customer confirms.
2. CMP-02 invokes the platform's damaged-card or lost/stolen-card replacement operation through CMP-03 (IF-02 enhanced → IF-03), synchronously within the journey's interaction. The platform returns its outcome within the initiating interaction [Fact: REF-32]. The platform re-evaluates servicing conditions at submission, and the channel relies on no earlier result [Proposed: AD-03, AD-04] [Assumption: SASM-01].
3. **Accepted:** the channel shows the successful-submission confirmation with the BR-05 content. For lost/stolen, Accepted already guarantees the card has been made unusable, so the confirmation states it is no longer usable [Proposed: AD-04] [Fact: REF-32]. The platform initiates fulfillment as today (IF-05). Nothing about fulfillment status is presented.
4. **Eligibility restriction or validation failure:** the request could not be completed digitally, and the customer gets guidance to assisted servicing. Nothing says it was submitted [Proposed: AD-04].
5. **Technical failure or no response:** the same customer outcome as step 4. The design does not claim the request was submitted [Requirement: AC13], and it does not infer the final state from the outcome [Fact: REF-32]. Whether CMP-02 also checks replacement-request inquiry where the request is identifiable (AD-04/C) is left to detailed interface design.
6. **Lost/stolen, any non-Accepted outcome** [Proposed: AD-05]:
   - CMP-02 reads the existing card's status from the platform over the existing card inquiry (IF-02 → IF-03).
   - Where that status confirms the card is unusable, the customer is told the card can no longer be used.
   - Otherwise, including when the read fails, neither a usable nor an unusable status is presented as confirmed [Requirement: AC17]. Whether the inquiry yields a status that can be presented as confirmed is open [Open: SOI-11].
   - In every case, the customer is told the request could not be completed digitally and gets clear guidance to obtain prompt assisted servicing. Nothing suggests the card remains available for normal use [Requirement: AC14, AC16].
   - CMP-02 refers the case to Card Servicing Operations for the operational follow-up such cases require (TIF-03). The referral mechanism, and which outcome categories are referred, are not established [Open: SOI-10].

The design's working definition of the C02 boundary: the "successful submission" that the requirements treat as acceptance is the platform's Accepted outcome. It is returned in-session, so no separate "received" or "processing" state is shown to the customer [Proposed: AD-04]. See XA-04.

### 7.3 Responsibilities of the major participating components

| Component | Target responsibility in this change |
|---|---|
| CMP-01 Digital Banking Channel | Hosts the journey: card and reason selection, review, verification step where required, confirmation, guidance when the request cannot be completed digitally, and the lost/stolen partial-failure outcome. Presents only customer-safe outcomes. Holds no authoritative status and applies no eligibility rules. |
| CMP-02 Digital Banking Experience API | Orchestrates the journey for the channel. Consumes the Card Servicing API digital-consumer contract with the servicing context. Translates the four outcome categories into customer-safe outcome classes and withholds staff-oriented information. After a non-Accepted lost/stolen outcome, reads card status and refers the case to operational follow-up. Obtains the delivery destination. Records customer-initiated replacement actions as the audit expectations require (SOI-04). Holds no persistent replacement state. |
| CMP-03 Card Servicing API | Exposes eligibility assessment and damaged and lost/stolen replacement to an approved digital consumer, through consumer-facing contract and authorization changes (detail for detailed interface design). Remains the single enterprise interface to the operations. |
| CMP-04 Debit Card Management Platform | Unchanged role and no new core replacement capability [Fact: REF-32]. Evaluates eligibility and restrictions, executes replacement with its existing card treatment and lost/stolen guarantee, returns the outcome in-session, initiates fulfillment, and remains the authoritative source of card status. |
| CMP-06 Customer Profile Service | Unchanged. Remains the authoritative source of the maintained address read for review and confirmation. |
| CMP-07 Enterprise Identity Service | Unchanged authentication. Provides additional verification for the scenarios formal assessment requires, through the existing framework capability (SOI-04). |
| Card Servicing Operations (operational team named in REF-32; not a system) | Existing investigation and servicing follow-up for exception cases, now also receiving digital-originated referrals (TIF-03). Its handling is unchanged. |
| CMP-05, CMP-08 | Unchanged: fulfillment downstream of acceptance; assisted servicing as the destination for requests that cannot be completed digitally. |

## 8. Solution architecture diagrams

**Diagram set and basis.** For CR-2026-0147 the client requires at minimum a solution context diagram and a solution interaction/data-flow diagram ([solution-assessment-start.md — Required architecture diagrams](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-start.md#required-architecture-diagrams)). The template mandates no notation ([REF-14](#22-supporting-references)).

| Client-required view | File | What it shows |
|---|---|---|
| Solution context diagram | [target-context-diagram.md](target-context-diagram.md) | The digital-banking capability, the existing systems, services and operational team involved, external boundaries, and each existing, proposed and conditional integration with its impact |
| Solution interaction/data-flow diagram | [target-interaction-diagram.md](target-interaction-diagram.md) | Runtime interactions and information movement for J1 (start, eligibility, review) and J2 (submission and outcome, with outcome branches, lost/stolen partial-failure handling and conditional segments) |

The diagram files hold the only copy of the Mermaid source.

## 9. Component impacts

Impacted-component / dependency inventory (template supporting output). Names are as the evidence gives them; owners are as recorded in [REF-12](#22-supporting-references) and [REF-11](#22-supporting-references).

| Key | Name | Impact | Target responsibility | Nature of change | Responsible application / team (as recorded) | Dependency relationship | Governing AD | Open items |
|---|---|---|---|---|---|---|---|---|
| CMP-01 | Digital Banking Channel | Modified | Section 7.3 | New customer journey; outcome presentation including lost/stolen partial-failure outcomes; conditional verification step | Digital Banking Engineering | Depends on CMP-02, CMP-07 | AD-02, AD-04, AD-05, AD-06 | SOI-04, SOI-11 |
| CMP-02 | Digital Banking Experience API | Modified | Section 7.3 | New replacement orchestration and outcome translation; new consumer of replacement operations; post-failure status read; exception referral; delivery-destination retrieval; audit | Digital Banking Services | Depends on CMP-03; CMP-06 (TIF-01 or existing path); Card Servicing Operations (TIF-03) | AD-01, AD-02, AD-03, AD-04, AD-05, AD-07 | SOI-05, SOI-10, SOI-11 |
| CMP-03 | Card Servicing API | Modified | Section 7.3 | Consumer-facing contract and authorization changes for the replacement operations, confirmed as needed [Fact: REF-32]; detail for detailed interface design | Card Technology; designated representative Owen Clarke | Depends on CMP-04 | AD-01 | SOI-04 (authorization conditions), SOI-07 |
| CMP-04 | Debit Card Management Platform | Reused unchanged | Section 7.3 | None proposed. The platform supports the operations "without requiring a new core replacement capability" [Fact: REF-32] | Card Platforms; designated representative Victor Chen | Initiates CMP-05 | AD-01 | SASM-01 |
| CMP-05 | Card Fulfillment Service | Reused unchanged | Fulfillment after acceptance | None | Card Operations Technology | Downstream of CMP-04 (IF-05) | — | None (CS-04 later activity) |
| CMP-06 | Customer Profile Service | Reused unchanged | Authoritative maintained address | None to the service. A new consumer relationship from CMP-02 may be needed (TIF-01); whether that needs consumer-access change on CMP-06 is not established | Customer Platforms | Read by CMP-02 | AD-07 | SOI-05 |
| CMP-07 | Enterprise Identity Service | Unresolved | Authentication (unchanged); additional verification where required | Depends on formal control assessment, and on whether the "existing identity framework" in REF-13 is provided by CMP-07, which the evidence does not state | Identity & Access Engineering (no named lead) | Supplies identity context to CMP-01 | AD-06 | SOI-04, SOI-09 |
| CMP-08 | Existing card-servicing tooling (assisted servicing) | Reused unchanged | Destination for requests that cannot be completed digitally | None | Not established (CSG-003) | Uses CMP-03 (IF-08) | AD-01 | Unresolved ownership CSG-003; role in the referral mechanism, if any, SOI-10 |

No new component (TCMP) is proposed. AD-02/B, a dedicated replacement service, was considered and not recommended. Card Servicing Operations is an existing operational team, not a component. It participates as the receiver of TIF-03, and its handling is unchanged.

## 10. Integration and interface impacts

Interface inventory (template supporting output). This is not an interface specification.

| Key | Source → Target | Purpose | Impact | Interaction style | Significant behaviour | Governing AD | Open items |
|---|---|---|---|---|---|---|---|
| IF-01 | CMP-01 → CMP-02 | Card information (existing); replacement journey requests (new) | Enhanced | Synchronous request/response (established, REF-12) | Returns customer-safe outcome classes only | AD-02, AD-04, AD-05 | — |
| IF-02 | CMP-02 → CMP-03 | Card inquiry (existing, also used after a non-Accepted lost/stolen outcome); eligibility assessment and damaged and lost/stolen replacement under a digital-consumer contract (new) | Enhanced | Established synchronous for inquiry (REF-12). For replacement operations, synchronous is proposed (AD-04/A); the operation returns Accepted within the initiating interaction (REF-32) | Carries the servicing context, including servicing origin and servicing authorization context. Returns the four outcome categories as distinct outcomes; the permitted supporting information is for detailed interface design (REF-32) | AD-01, AD-03, AD-04, AD-05 | SOI-04, SOI-07, SOI-11 |
| IF-03 | CMP-03 → CMP-04 | Card information; the existing replacement operations | Reused | Synchronous for "relevant existing operations" (REF-12); replacement operations return Accepted within the initiating interaction (REF-32) | Lost/stolen acceptance guarantee; four outcome categories (REF-13, REF-32) | AD-01 | — |
| IF-05 | CMP-04 → CMP-05 | Fulfillment initiation | Reused | Asynchronous (established) | Not reversed by fulfillment failure for lost/stolen (REF-13) | — | — |
| IF-06 | Existing servicing process → CMP-06 | Maintained address for servicing/fulfillment | Reused | Synchronous (established) | Calling component not established. Delivery information is part of the servicing context, "obtained through the established servicing process" (REF-32) | AD-07 | SOI-05 |
| IF-07 | CMP-07 → CMP-01 | Authentication and identity/session context | Reused | Not established (CSG-002) | Context propagates to CMP-02 and on to servicing calls | AD-06 | SOI-04 |
| IF-08 | CMP-08 → CMP-03 | Assisted replacement | Reused | Not stated | Unchanged | AD-01 | — |
| TIF-01 | CMP-02 → CMP-06 | Read maintained address for review and confirmation | New [Conditional: SOI-05] — only if no existing Digital Banking path exists | Synchronous (proposed, AD-07) | Read only; personal data (section 11) | AD-07 | SOI-05 |
| TIF-02 | CMP-01 → CMP-07 | Additional customer verification before lost/stolen submission (and other scenarios if required) | New [Conditional: SOI-04] | Not proposed; mechanism for detailed design | Uses the existing verification capability; not applied unless formal assessment requires it | AD-06 | SOI-04, SOI-09 |
| TIF-03 | CMP-02 → Card Servicing Operations (exception handling) | Refer a digital-originated lost/stolen non-Accepted case for operational investigation and follow-up | New | Not proposed; mechanism not established | Carries what operational follow-up needs to identify customer, card and outcome; content for detailed design. Feeds the existing exception-handling path; does not change it | AD-05 | SOI-10 |

## 11. Data considerations and flows

- **Identity/session context:** from CMP-07 to CMP-01, available to CMP-02 [Fact: REF-13], and passed to CMP-03 as customer identity in the servicing context, so the platform can check card ownership (BR-02) [Proposed: AD-01].
- **Card information:** existing inquiry data, unchanged [Fact: REF-12]. It is also read after a non-Accepted lost/stolen outcome to obtain the platform's authoritative card status [Proposed: AD-05] [Open: SOI-11].
- **Replacement request:** the servicing context the operations require [Fact: REF-32]: customer identity, card identity, reason, servicing authorization context, servicing origin (digital channel) and delivery information. It moves from CMP-02 through CMP-03 to CMP-04. The servicing authorization context comes from the digital-consumer authorization arrangement, not from the session alone [Fact: REF-32] [Open: SOI-04]. Whether CMP-02 supplies the delivery information or the servicing process obtains it is for detailed interface design.
- **Outcomes:** the four categories from CMP-03 to CMP-02 [Fact: REF-32]. CMP-02 reduces them to customer-safe classes:
  - confirmation;
  - cannot complete digitally;
  - lost/stolen not completed, with the card's status confirmed unusable or not confirmed.

  Staff-oriented operational information and technical detail stay within CMP-02 for logging and support, and are not sent to the channel [Proposed: AD-02] [Requirement: BR-03].
- **Exception referral:** identifying information for a lost/stolen non-Accepted case, from CMP-02 to Card Servicing Operations [Proposed: AD-05]. It includes customer and card details. Content and mechanism are open [Open: SOI-10].
- **Delivery destination:** the maintained address, read from CMP-06 for display [Proposed: AD-07]. The replacement operation does not require the customer to enter a new address [Fact: REF-32]. The design proposes no replacement-specific address [Fact: REF-12].
- **Storage:** Digital Banking stores no authoritative card status, eligibility or fulfillment status [Constraint: CON-01]. Audit records of customer-initiated replacement actions are expected [Constraint: SCON-01]. Formal assessment determines the "required evidence of customer initiation, replacement reason, servicing outcome and relevant control events" [Fact: REF-32] [Open: SOI-04].
- **Sensitive data:** customer identity, card details and the maintained mailing address, in a new digital journey and in the new referral. Whether the new digital use requires additional privacy assessment or conditions is for formal determination [Fact: REF-32] [Open: SOI-04].

## 12. Identity and access considerations

- **Current facts:**
  - Authentication is by the established enterprise customer-authentication service, and the authenticated context is available to CMP-02 [Fact: REF-13].
  - An additional-verification capability exists. It is not automatically applied, and its existence does not make it required [Fact: REF-13].
  - Assisted verification procedures "cannot simply be assumed equivalent to digital-channel authentication" [Fact: REF-13].
  - The replacement operations require a servicing authorization context "establishing that the invoking consumer is authorized to perform the servicing operation", and the digital session does not by itself establish it [Fact: REF-32].
- **Proposals:**
  - Every replacement operation is invoked with the authenticated customer's identity as part of the servicing context. Ownership is enforced by the platform's eligibility rules, not asserted by the channel [Proposed: AD-01, AD-03].
  - Access to replacement operations becomes an approved consumer relationship for CMP-02, with the servicing authorization context and digital-channel origin established through that arrangement. It is granted only for the operations this journey needs: eligibility assessment, damaged and lost/stolen replacement, and existing card inquiry. Replacement-request inquiry is included only if detailed interface design adopts AD-04/C [Proposed: AD-01].
  - A scenario-aware additional-verification point exists before submission [Proposed: AD-06].
- **Identity and authorization boundaries**, as REF-32 asks them to be described before approval:
  - The customer authenticates at CMP-07 and CMP-01.
  - CMP-02 is the only Digital Banking component that invokes servicing operations, and it does so as an approved consumer.
  - CMP-03 enforces consumer authorization.
  - CMP-04 enforces card ownership and eligibility.
  - The channel never invokes servicing directly.
- **Open:**
  - whether verification is required for each scenario;
  - the authorization conditions for the digital consumer;
  - audit evidence [Open: SOI-04];
  - who approves new consumer access to the replacement operations [Open: SOI-07].

## 13. Non-functional requirements

No NFR target is established in the accepted requirements or the client material for this change, and none is invented [Open: SOI-06]. Architecture-relevant consequences of the design:

- **Availability and resilience:** submission depends synchronously on CMP-02, CMP-03 and CMP-04. When any of them is unavailable, the journey gives the "cannot be completed digitally" outcome, and assisted servicing remains (CON-08). For lost/stolen, a timeout is handled as a technical failure under AD-04 and AD-05, including the status read and the referral.
- **Duplicate submission:** a retry after an uncertain outcome is refused by the platform's "replacement already in progress" condition [Assumption: SASM-01].
- **Accessibility, performance and scalability:** no client targets are supplied. These are for detailed design under the bank's existing digital-banking standards, which are not in the repository (SOI-06).
- **Supportability:** see section 15.

## 14. Security, privacy and control considerations

No control conclusion is drawn here. Control functions determine their own conclusions ([REF-18](#22-supporting-references)). The preliminary guidance in REF-32 is "not formal control approval", and "That is not equivalent to approving the proposed architecture."

- **Existing expectations to be met** [Constraint: SCON-01]: authenticated and appropriately authorized access to servicing operations, protection of customer information, assessment of sensitive actions for additional verification, and auditability of customer-initiated servicing actions. The design addresses each structurally:
  - identity and servicing authorization context on every operation;
  - customer-safe outcome filtering;
  - the AD-06 verification point;
  - audit at CMP-02.
- **Architecture assessment condition** [Constraint: SCON-04]: the design must preserve the ability to satisfy whatever verification requirements formal assessment establishes. AD-06/B does this; it introduces no particular verification mechanism.
- **Formal determinations outstanding** [Open: SOI-04], as REF-32 lists them:
  - authentication: whether additional verification is required for damaged, lost or stolen;
  - authorization: conditions for the digital consumer invoking replacement servicing;
  - audit: required evidence of customer initiation, reason, outcome and control events;
  - security: whether the servicing interactions and the handling of sensitive information meet applicable standards;
  - privacy: whether the new digital use of customer, card and address information needs additional assessment or conditions.

  The functions are named by function only. REF-32 names them Identity & Access Engineering, Digital Channel Security Architecture, Card Servicing Controls and Privacy. REF-13 names Security Architecture (Digital Channel Security) and Card Operations Controls (Card Servicing Control). Both namings are kept as given.
- **Before architecture approval, the control representatives expect** [Fact: REF-32]. The design's response is listed against each:
  - identity and authorization boundaries described: section 12;
  - significant servicing actions and data movement identified: sections 7.2 and 11, and the diagrams;
  - verification treatment understood: AD-06;
  - formal assessment activities and accountable functions identified: this section;
  - no known unresolved control issue that could fundamentally invalidate the architecture: none known to this design. The agreement that the verification requirement may remain conditional at review "has not yet been granted" [Open: SOI-09].
- **Design-identified considerations for the functions:**
  - the new consumer class on the replacement operations (AD-01);
  - the lost/stolen card being made unusable by a customer-initiated digital action;
  - withholding staff-oriented outcome information from customers (AD-02);
  - the post-failure status read and the exception referral carrying customer and card information (AD-05);
  - audit of digital replacement actions.
- **Before implementation:** applicable control requirements must be formally determined and incorporated before the affected functionality is implemented or enabled [Constraint: SCON-05].

## 15. Operational and support considerations

- **Logging and monitoring:** CMP-02 logs each replacement interaction with its servicing outcome, including detail withheld from the customer, and correlates it with the Card Servicing API interaction. Digital Banking support can then trace a customer's request [Proposed: AD-02]. Monitoring configuration is for later operational design.
- **Support ownership:** Digital Banking has no support procedure or dashboard for this journey today [Fact: REF-12]. A new support procedure is needed (later operational design) [Open: SOI-06]. Card Platform and Card Fulfillment keep their existing monitoring and support [Fact: REF-12].
- **Failure and recovery:**
  - Technical failures never produce a confirmation (AD-04).
  - Lost/stolen partial failures leave the card unusable and require operational follow-up [Fact: REF-32]. The design refers digital-originated cases to Card Servicing Operations (TIF-03), and also guides the customer to prompt assisted service (AD-05).
  - The referral mechanism and the "operational integration details for exception referral" are open [Fact: REF-32] [Open: SOI-10]. Business-operational handling is stated in REF-32 to sit with Sofia Bennett's organization. That statement is recorded as given and is not used here to assign ownership.
  - Detailed recovery, reconciliation and intermediate statuses are not designed here [Constraint: SCON-02].
- **Assisted servicing:** customers routed from the digital journey reach the existing assisted process. The exact channel is RD-15. Assisted staff see the platform's state through their existing tooling.

## 16. Dependencies

| Dependency | Type | Basis |
|---|---|---|
| Card Technology (Card Servicing API) delivers the consumer-facing contract and authorization changes for the replacement operations | Team and system | AD-01; REF-32 |
| Card Platforms: no core replacement capability change; participation in contract and authorization detail as needed | Team and system | AD-01; REF-32 |
| Digital Banking Services (Experience API) and Digital Banking Engineering (Channel) build the orchestration and journey | Teams | AD-02 |
| Customer Platforms provides read access to the maintained address if TIF-01 is needed | Team | AD-07 [Conditional: SOI-05] |
| Identity & Access Engineering provides additional verification if required | Team | AD-06 [Conditional: SOI-04] |
| Card Servicing Operations receives digital-originated exception referrals through a mechanism to be established | Operational team | AD-05; SOI-10 |
| Formal control assessment by the functions named in REF-13 and REF-32, coordinated by Daniel Mercer | Decision | SOI-04; [REF-11](#22-supporting-references) |
| Agreement of the architecture reviewers and relevant control functions that verification may remain conditional at review | Decision | SOI-09; REF-32 |
| Approval of digital-consumer access to replacement operations (authority not established) | Decision | SOI-07 |
| RD-15 later UX/servicing refinement for exact assisted channel and wording, including the AC16 and AC17 outcome wording | Later activity | [REF-09](#22-supporting-references) |

## 17. Assumptions and constraints

### 17.1 Constraints

| Key | Constraint (as stated) | Source | What the source says it does not decide |
|---|---|---|---|
| CON-01 to CON-06 | As stated in [current-state assessment §6](../current-state/current-state-assessment.md#6-established-constraints): card status authority with the platform; restrictions enforced in the card-servicing environment, not duplicated as authoritative channel logic; Customer Profile Service authoritative for maintained address; fulfillment asynchronous; Digital Banking operates through the Experience API layer; no existing digital replacement interface | REF-12 §7 | "They do not themselves decide how the target solution must be structured." |
| CON-07, CON-08 | Existing products and servicing model; human-assisted servicing remains available | REF-01 | Not stated |
| CON-09 | "Current access to replacement operations is restricted to specifically approved servicing consumers." | REF-13 §1 | "a confirmed current capability gap, not a decision about how the target architecture should address it" |
| SCON-01 | Established organizational standards require "authenticated and appropriately authorized access to customer servicing operations; appropriate protection of customer information; assessment of sensitive servicing actions to determine whether additional verification is necessary; appropriate auditability of customer-initiated servicing actions." | REF-13 §3 (Security Architecture) | "existing organizational expectations, not newly introduced requirements for this change"; the standards themselves are not supplied. The current-state assessment recorded these as facts rather than constraints because the standards are not supplied; this design treats them as constraints the design must meet, with the same qualifier. |
| SCON-02 | Detailed internal recovery handling, intermediate statuses and operational recovery procedures "should not be invented during architecture assessment." | REF-13 §2 | Does not say where they will be defined |
| SCON-03 | The architect "cannot silently rewrite a requirement"; a business decision that design discovery requires to change returns to the accountable business owner, Maya Shah for this change | REF-15; REF-10 | — |
| SCON-04 | "The design must preserve the ability to satisfy whatever verification requirements the formal control assessment establishes." | REF-32 SOI-04 (control functions collectively; preliminary) | "This is an architecture assessment condition, not a decision to introduce a particular verification mechanism." |
| SCON-05 | "Applicable control requirements must be formally determined and incorporated before the affected functionality is implemented or enabled." | REF-32 SOI-04 (control functions collectively) | Does not state which functionality is affected; that follows from the formal determinations |

### 17.2 Assumptions

| Key | Assumption | Why currently necessary | Impact if false | Validating role or activity |
|---|---|---|---|---|
| SASM-01 | The platform's damaged-card and lost/stolen-card replacement operations each re-apply the replacement eligibility conditions at submission, including "another replacement is not already in progress". A repeated digital submission after an uncertain outcome is therefore refused rather than duplicated. Basis: the eligibility rules are platform-authoritative (REF-12 §2), and REF-13 §2 states the lost/stolen operation evaluates servicing conditions; neither states this for every operation, and REF-32 does not address it | AD-03 and AD-04 rely on the platform, not the channel, to prevent duplicate replacements after a technical failure | A duplicate-protection mechanism would be needed in CMP-02 or the CMP-03 contract, and AD-04 would need revisiting | Victor Chen, designated representative for Card Platform matters ([REF-11](#22-supporting-references)); detailed interface design |

## 18. Alternatives considered

Trade-offs cite evidence where marked; the rest is technical reasoning.

### AD-01 — How a digital replacement request reaches replacement servicing

| Option | Description | Trade-offs |
|---|---|---|
| AD-01/A | Card Servicing API gains a digital-consumer contract, approved consumer access and authorization arrangements for the replacement operations; the Experience API consumes it; platform operations are reused | Matches the client's confirmed reuse feasibility: the platform needs no new core capability, and reuse is "through the existing enterprise servicing interface, subject to the necessary consumer-facing contract and authorization changes" (REF-32). Keeps one enterprise interface and the platform's authority (CON-01, CON-02), and follows the existing channel → Experience API → Card Servicing API pattern (CON-05). Reuses the lost/stolen guarantee. Cost: Card Technology contract and authorization change, with detail for detailed interface design; formal authorization conditions (SOI-04); a new approval for consumer access (SOI-07). |
| AD-01/B | Reuse the existing operations and contract unchanged, by granting the Experience API access | **Ruled out by evidence:** the contract and authorization arrangements "are not currently sufficient for Digital Banking consumption" (REF-32), the servicing context differs, and some outcome information is meant for trained staff (REF-13). |
| AD-01/C | Route digital requests through the assisted-servicing application (CMP-08) | Keeps the only approved consumer. But it couples customer self-service to an unnamed application with no established owner (CSG-003). It would present a digitally authenticated request through a context built for staff-verified servicing, which REF-13 says cannot be assumed equivalent. The operations "do not inherently require a human employee to initiate replacement" (REF-32), so no staff step is needed. Not recommended. |
| AD-01/D | The Experience API integrates directly with the platform, bypassing the Card Servicing API | The operations are implemented behind the Card Servicing API (REF-13), and reuse is stated through it (REF-32). This would create a second access path around the consumer restrictions (CON-09), depart from the established pattern (CON-05) and require Card Platforms change. Not recommended. |

### AD-02 — Where digital orchestration and outcome translation live

| Option | Description | Trade-offs |
|---|---|---|
| AD-02/A | In the Digital Banking Experience API | It is already the backend-for-channel that "invoke[s] supported servicing capabilities" (REF-12). No new component or ownership. Keeps staff-oriented information off the device. Adds responsibility to an existing service. |
| AD-02/B | A new dedicated digital card-replacement service (TCMP) between the Experience API and the Card Servicing API | Isolates the servicing-context translation and could serve other channels. But it adds a component, deployment and ownership with no evidenced need for reuse, and no owner is established. Not recommended now. |
| AD-02/C | In the Digital Banking Channel | Would move servicing outcome detail, including staff-oriented information, to the customer's device, which conflicts with BR-03 and REF-13. It risks channel-side rule logic (CON-02). Not recommended. |

### AD-03 — When eligibility is determined

| Option | Description | Trade-offs |
|---|---|---|
| AD-03/A | Call eligibility assessment after card and reason are chosen and before review; the replacement operation re-evaluates at submission | Routes ineligible customers before they review. May supply the damaged-card disclosure (SOI-08). The platform stays authoritative at submission (SASM-01). Two operations exposed. |
| AD-03/B | Submission only; eligibility is evaluated inside the replacement operation | Fewer operations exposed. But the customer learns of ineligibility only after reviewing and confirming, and the pre-submission damaged-card disclosure has no source. |
| AD-03/C | Channel pre-filters cards using inquiry data, then submits | Implies channel rule logic, contrary to CON-02. Not recommended as an eligibility mechanism. |

### AD-04 — How the submission outcome is determined and confirmed

| Option | Description | Trade-offs |
|---|---|---|
| AD-04/A | Synchronous submission; confirmation only on Accepted; every other outcome follows the BR-03 path | Directly satisfies AC1, AC13 and AC15. The operation returns Accepted within the initiating interaction (REF-32), and the lost/stolen guarantee makes the confirmation truthful. Needs no Digital Banking state. Cost: an uncertain technical failure that was in fact accepted is shown as "not completed" (RSK-03). |
| AD-04/B | Asynchronous: record "received", confirm acceptance later | **Not needed on evidence:** Accepted is returned "during the initiating servicing interaction" (REF-32). It would also introduce a customer-visible received/accepted distinction, a Digital Banking request store and a notification path. |
| AD-04/C | AD-04/A plus a replacement-request inquiry after a technical failure, to confirm whether the request was in fact accepted | Inquiry can establish the state of a request "where a request has been successfully recorded and is identifiable", but not every partial-failure outcome (REF-32). It could reduce RSK-03 where the request is identifiable, and gives no certainty otherwise. A refinement for detailed interface design, within the client's open item "detailed handling of uncertain outcomes"; not an architecture-level choice. |

### AD-05 — Handling a lost/stolen request that is not accepted

The question now is how the journey meets AC16 and AC17, given that the final card status cannot be reliably read from the replacement outcome and that such cases need operational follow-up (REF-32).

| Option | Description | Trade-offs |
|---|---|---|
| AD-05/A | Present the not-completed outcome with neither status confirmed, and give guidance to prompt assisted service. Make no status read and no referral | Meets AC16 and the uncertain branch of AC17 with no new interaction. But the customer never learns that the card is unusable, even where the platform could confirm it. Follow-up then depends on the customer contacting assisted servicing, although such cases "require operational follow-up" (REF-32). This leaves RSK-04. |
| AD-05/B | After a non-Accepted outcome, read the card's authoritative status over the existing card inquiry. Tell the customer the card can no longer be used where that status confirms it; otherwise neither status is confirmed | Gives both AC17 branches a source: the authoritative status remains with the platform (REF-32), and the inquiry path reads platform data (REF-12). Uses existing consumer access. Whether the inquiry yields a status that can be presented as confirmed is not established (SOI-11). If it cannot, the outcome falls back to the uncertain branch, which still meets AC17. |
| AD-05/C | Refer the case from the digital path to Card Servicing Operations' existing exception handling | Puts digital-originated cases on the same follow-up path as assisted ones (REF-32), and reduces RSK-04. Adds one new interaction (TIF-03). Its mechanism and "operational integration details" are not established, and the client places them in remaining engineering (REF-32; SOI-10). |

/B and /C are complementary, and neither excludes the guidance in /A.

### AD-06 — Customer verification posture per scenario

| Option | Description | Trade-offs |
|---|---|---|
| AD-06/A | Existing session for all scenarios | **Ruled out by evidence:** the control representatives "do not authorize the design to assume that the existing authenticated session is sufficient for all scenarios" (REF-32). |
| AD-06/B | Scenario-aware verification point before submission, using the existing verification capability; enabled per scenario as formal assessment determines | Meets the stated condition that the design "preserve the ability to satisfy whatever verification requirements the formal control assessment establishes" (SCON-04). Keeps lost and stolen distinct (BR-01). Adds one conditional interaction (TIF-02). |
| AD-06/C | Additional verification for every scenario | The control representatives "do not require ... that additional verification is mandatory for every replacement scenario" (REF-32). Adds friction without an evidenced requirement. Could be configured within AD-06/B if assessment requires it. |

### AD-07 — Source and path for the delivery destination

| Option | Description | Trade-offs |
|---|---|---|
| AD-07/A | Experience API reads the maintained address from Customer Profile Service (TIF-01) | Uses the authoritative source (CON-03), the same one servicing uses. Adds an interface and moves personal data into the journey. |
| AD-07/B | Reuse an existing Digital Banking path to the maintained address, if one exists | No new interface, but its existence is not established (CSG-001). |
| AD-07/C | Destination returned by the card-servicing path (for example from eligibility assessment) | No evidence the operations return it. Delivery information is an input the servicing process obtains (REF-32), not an established output. Not viable on current evidence. |

## 19. Architecture decisions

Every decision is *Proposed*. Aisha Rahman, as design owner, has authority for "normal solution-design decisions within established architecture standards and the scope of the change" ([REF-18](#22-supporting-references)). Her position is not recorded for any decision. No decision is recorded as approved. REF-32 confirms technical facts and feasibility. It expressly approves no target design.

| AD | Decision considered | Recommended direction | Rationale | Dependencies and assumptions | Unresolved conditions and conditional option | Status | Authority | ADR candidate |
|---|---|---|---|---|---|---|---|---|
| AD-01 | How a digital replacement request reaches replacement servicing | AD-01/A | Fits DRV-02, DRV-05 and DRV-09. Matches the client's confirmed reuse feasibility (REF-32). The only option that keeps a single enterprise interface and the platform's guarantees | CON-09; SOI-07 | Detailed contract and authorization changes: detailed interface design. Authorization conditions for the digital consumer: SOI-04. Approval of consumer access: SOI-07 | Proposed | Solution Architect within standards. Approval of consumer access to the replacement operations: authority not established (SOI-07). No enterprise-standard exception is identified; the standards are not supplied | **Yes.** Template criterion: "decisions with value beyond the immediate Solution Design, or decisions future teams need independently". It establishes digital-consumer access to enterprise replacement operations, which Card Technology and later digital servicing changes would need independently of this design. Created only on user instruction. |
| AD-02 | Where orchestration and outcome translation live | AD-02/A | Existing backend-for-channel role; no new ownership; keeps staff-oriented information off the device (DRV-04) | CSG-004 (later activity) | The four categories are available to an authorized digital consumer (REF-32). The permitted supporting information is for detailed interface design, with privacy and security aspects under SOI-04 | Proposed | Solution Architect | No; local to this design |
| AD-03 | When eligibility is determined | AD-03/A | Early truthful routing (DRV-04); possible source for the damaged-card disclosure; platform stays authoritative (DRV-02) | SASM-01 | SOI-08 (damaged-card disclosure). If it cannot be indicated, the review presents the permissive treatment (XA-02) | Proposed | Solution Architect | No |
| AD-04 | How the submission outcome is determined and confirmed | AD-04/A | Satisfies AC1, AC13 and AC15 using the in-session Accepted outcome and the platform's guarantee; no Digital Banking state (DRV-02, DRV-03, DRV-04). Settles the C02 boundary as Accepted | SASM-01; CSG-004 (later activity) | AD-04/C may be adopted in detailed interface design for identifiable requests | Proposed | Solution Architect; the customer-facing meaning stays as the requirements state it (Maya Shah) | No |
| AD-05 | Handling a lost/stolen request that is not accepted | AD-05/B with AD-05/C, plus the customer guidance AC16 requires | Gives both AC17 branches an authoritative source, and puts digital-originated cases on the existing follow-up path (DRV-03, DRV-04, DRV-10) | CS-02 (later activity); AC16, AC17 | SOI-11: if the status cannot be presented as confirmed, the uncertain branch always applies (the AD-05/A presentation), with the referral unchanged. SOI-10: referral mechanism and scope | Proposed | Solution Architect for design. The business outcome is decided by Maya Shah and is in the accepted requirements (AC16, AC17) | No |
| AD-06 | Verification posture per scenario | AD-06/B | Meets the client's architecture assessment condition (SCON-04) without presuming the formal conclusion (DRV-06); keeps lost and stolen distinct (BR-01) | CS-05; CSG-002 | SOI-04 determines enablement per scenario and any authorization or audit treatment. SOI-09: agreement that the determination will not need fundamental redesign | Proposed | Solution Architect for structure. Control conclusions: the control functions (REF-18). The SOI-09 agreement: architecture reviewers and relevant control functions (REF-32) | No |
| AD-07 | Source and path for the delivery destination | Source CMP-06 always; AD-07/B if an existing path exists, else AD-07/A | Authoritative source (DRV-07); avoids a new interface where one exists | CSG-001 | SOI-05 (path). Whether the address also moves in the replacement request: detailed interface design | Proposed | Solution Architect | No |

## 20. Risks, issues and open questions

| RSK | Risk or issue | Impact | Ownership (where established) | Expected resolution activity |
|---|---|---|---|---|
| RSK-01 | The Card Servicing API contract and authorization changes prove larger than expected. Platform change is no longer indicated (REF-32) | Delivery scope and sequencing grow on the Card Technology side | Not established. Owen Clarke and Victor Chen are designated representatives, not owners of the risk | Detailed interface design |
| RSK-02 | The authority that approves digital-consumer access to replacement operations is not established | Delay to AD-01 | Not established | SOI-07; Digital Architecture Review |
| RSK-03 | A technical failure that was in fact accepted is shown to the customer as "not completed digitally" | Customer contacts assisted servicing unnecessarily; for lost/stolen the card is already unusable, which is consistent with AC15 | — | AD-04/C in detailed interface design, for identifiable requests; RD-15 guidance wording |
| RSK-04 | A digital-originated lost/stolen partial failure is not followed up, because the referral mechanism is not yet established | Customer without a working card and no accepted replacement | Not established | SOI-10; detailed operational integration. Mitigated by the AC16 guidance to prompt assisted service |
| RSK-05 | Formal control assessment requires verification, authorization or audit treatment beyond what AD-06 accommodates | Identity integration change; possible control conditions before implementation (SCON-05) | Control functions, for their conclusions | SOI-04 |
| RSK-06 | The maintained address shown at review differs from the one used at fulfillment if it changes in between | Customer sees an outdated destination | — | Detailed design; CS-06 under RD-15 |
| RSK-07 | No NFR targets or Digital Banking support procedure exist for the journey | Operability gaps at go-live | Not established | SOI-06; later operational design |
| RSK-08 | The architecture reviewers and control functions do not agree that the verification requirement can remain conditional | The design cannot pass architecture review with SOI-04 open, and must wait for formal determination | Architecture reviewers and control functions (REF-32); reviewer not established | SOI-09; Digital Architecture Review |

**Open questions** (detail in [solution-open-items.md](solution-open-items.md)):
- SOI-01: answered (REF-32).
- SOI-02: answered in part (REF-32); part (a) carried as SOI-08.
- SOI-03: answered (REF-32); in the accepted requirements as AC16 and AC17.
- SOI-04: formal control applicability (CS-05). Preliminary guidance received; formal assessment outstanding.
- SOI-05: existing path to the maintained address (CSG-001).
- SOI-06: NFR targets and support standards.
- SOI-07: authority for consumer-access approval.
- SOI-08: whether eligibility assessment can indicate a damaged-card disabling condition.
- SOI-09: agreement on conditional verification at architecture review.
- SOI-10: exception-referral mechanism and scope (CS-02).
- SOI-11: whether the post-failure card inquiry yields a confirmable status.

Current-state gap dispositions are in section 6.1.

## 21. Delivery considerations

- **Sequencing:** the Card Servicing API consumer-facing contract and authorization changes precede Experience API and channel work. No platform change is indicated (REF-32). The exception-referral integration (SOI-10) must be in place before lost/stolen is enabled, or RSK-04 stands.
- **Control assessment:** applicable control requirements must be formally determined and incorporated before the affected functionality is implemented or enabled [Constraint: SCON-05]. This is likely to gate lost/stolen at least.
- **Coexistence:** assisted replacement (IF-08) continues unchanged alongside the digital path. Both reach the same platform operations, so the platform's "replacement already in progress" rule governs concurrent requests across channels [Assumption: SASM-01]. Card Servicing Operations receives exception cases from both paths.
- **Rollout:** no migration is involved. Releasing scenarios in stages is not proposed (for example, damaged before lost/stolen while control assessment completes). It would change the delivered business scope and would be Maya Shah's decision. Maya Shah's SOI-03 authorization "is not authorization to redesign the journey or introduce additional replacement scenarios" (REF-32).

## 22. Supporting references

| REF | Source | Provider role | Type | Authority and scope as recorded | Current-state SRC |
|---|---|---|---|---|---|
| REF-01 | [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md) | Digital Banking Product (requestor); updates authorized by the Client Delivery Lead and Maya Shah | Client change evidence | Title, classification, scope, exclusions, constraints | SRC-04 |
| REF-02 | [client-clarifications.md](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md) | Client Delivery Lead | Client change evidence | Classification rationale; handling of open items; control-participant coordination | SRC-05 |
| REF-03 | [owner-confirmation.md](../../../enterprise-inputs/changes/CR-2026-0147/owner-confirmation.md) | Client Delivery Lead | Client change evidence | Maya Shah as accountable business/product owner | SRC-12 |
| REF-04 | [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md) | Client Delivery Lead | Client change evidence | Requirements-discovery role holders | SRC-09 |
| REF-05 | [discovery-responses-round-1.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md) | Client Delivery Lead; Maya Shah (decisions) | Client change evidence | RD-06 constraints; no speculative constraints | SRC-10 |
| REF-06 | [discovery-responses-round-2.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md) | Client Delivery Lead; Sofia Bennett (servicing rules); Maya Shah (decisions) | Client change evidence | Existing servicing eligibility and scenario treatment (business behaviour) | SRC-02 |
| REF-07 | [discovery-responses-round-3.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md) | Client Delivery Lead; Maya Shah (decisions) | Client change evidence | Lost/stolen invariant; submission/acceptance interpretation; address-change boundary | SRC-03 |
| REF-08 | [discovery-responses-round-4.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md) | Client Delivery Lead | Client change evidence | RD-19 coordination of later items | SRC-11 |
| REF-09 | [business-acceptance.md](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md) | Maya Shah, accountable business/product owner (relayed) | Client change evidence | Acceptance of the package; C01 to C03 positions; deferred items; not architecture approval. Updated 2026-12-03: conditional acceptance, then final confirmation of the SOI-03 refinement; the package "retains business acceptance" | SRC-06 |
| REF-10 | [solution-assessment-start.md](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-start.md) | Client Delivery Lead | Client change evidence | Applicability; entry conditions satisfied; starting position; business authority; required diagrams; identifiers | SRC-07 |
| REF-11 | [solution-assessment-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-participants.md) | Client Delivery Lead | Client change evidence | Solution-assessment role holders; designated representatives Owen Clarke and Victor Chen; review route; control specialists not yet established | SRC-08 |
| REF-12 | [current-state-evidence-pack.md](../../../enterprise-inputs/changes/CR-2026-0147/current-state-evidence-pack.md) | Client Delivery Lead | Client change evidence | Authoritative current-state input; per-source scope in its §9 | SRC-01 |
| REF-13 | [current-state-technical-clarification.md](../../../enterprise-inputs/changes/CR-2026-0147/current-state-technical-clarification.md) | Client Delivery Lead (consolidated); named per section | Client change evidence | Authoritative change-specific technical evidence for CS-01, CS-02, CS-05 and CSG-004; per-section authority as recorded; control input preliminary, not approval | SRC-25 |
| REF-14 | [solution-design-template.md](../../../enterprise-inputs/templates/solution-design-template.md) | Client Delivery Lead | Governing material | Moderate digital-channel enhancements | SRC-19 |
| REF-15 | [solution-design-standard.md](../../../enterprise-inputs/standards/solution-design-standard.md) | Client Delivery Lead | Governing material | Moderate digital-channel enhancements | SRC-16 |
| REF-16 | [solution-readiness-standard.md](../../../enterprise-inputs/standards/solution-readiness-standard.md) | Client Delivery Lead | Governing material | Moderate digital-channel enhancements | SRC-17 |
| REF-17 | [solution-assessment-entry-standard.md](../../../enterprise-inputs/standards/solution-assessment-entry-standard.md) | Client Delivery Lead | Governing material | Moderate digital-channel enhancements | SRC-15 |
| REF-18 | [solution-assessment-participants-guidance.md](../../../enterprise-inputs/guidance/solution-assessment-participants-guidance.md) | Client Delivery Lead | Governing material | Moderate digital-channel enhancements; decision authority and approval | SRC-18 |
| REF-19 | [delivery-principles.md](../../../enterprise-inputs/guidance/delivery-principles.md) | Client Delivery Lead | Governing material | All delivery activities | SRC-20 |
| REF-20 | [initial-change-classification-model.md](../../../enterprise-inputs/standards/initial-change-classification-model.md) | Client | Governing material | Classification definitions (context) | SRC-21 |
| REF-21 | [feature.md](../requirements/feature.md) | Delivery output accepted by Maya Shah (REF-09) | Accepted requirements | Business intent only. Feature content unchanged by the SOI-03 refinement | SRC-13 |
| REF-22 | [user-stories.md](../requirements/user-stories.md) | Delivery output accepted by Maya Shah (REF-09) | Accepted requirements | Business intent only. Includes F01-S01-AC16 and AC17 (SOI-03 refinement, accepted) | SRC-14 |
| REF-23 | [requirements-readiness-assessment.md](../requirements/requirements-readiness-assessment.md) | Requirements-elaboration workflow | Other delivery context | Working self-check | SRC-22 |
| REF-24 | [independent-review-001.md](../requirements-reviews/independent-review-001.md) | Requirements-reviewer workflow | Requirements review context | Advisory; "No blocking findings" | SRC-23 |
| REF-25 | [review-findings-tracker.md](../requirements/review-findings-tracker.md) | Requirements-elaboration workflow | Requirements review context | Finding dispositions; C01, C02 and L01 to L04 deferred | SRC-24 |
| REF-26 | [current-state-assessment.md](../current-state/current-state-assessment.md) | Current-state-impact workflow | Current-state working artifact | Working; CON, CSG, RIM keys; refreshed 2026-12-04 with SRC-26, SRC-27 | — |
| REF-27 | [current-state-components.md](../current-state/current-state-components.md) | Current-state-impact workflow | Current-state working artifact | CMP keys | — |
| REF-28 | [current-state-interfaces.md](../current-state/current-state-interfaces.md) | Current-state-impact workflow | Current-state working artifact | IF keys | — |
| REF-29 | [current-state-context-diagram.md](../current-state/current-state-context-diagram.md) | Current-state-impact workflow | Current-state working artifact | Current context | — |
| REF-30 | [current-state-flow-diagram.md](../current-state/current-state-flow-diagram.md) | Current-state-impact workflow | Current-state working artifact | Current flows | — |
| REF-31 | [current-state-readiness.md](../current-state/current-state-readiness.md) | Current-state-impact workflow | Current-state working artifact | Gap triage; "Ready with material evidence gaps"; refreshed 2026-12-04 | — |
| REF-32 | [solution-design-clarification.md](../../../enterprise-inputs/changes/CR-2026-0147/solution-design-clarification.md) | Client Delivery Lead (prepared for Aisha Rahman; coordinated by Daniel Mercer); recorded 2026-12-03, relayed by the workspace user (relaying role not stated) | Client change evidence | Accepted as "authoritative change-specific evidence". Scope SOI-01 to SOI-04. Per-section authority as recorded: SOI-01 and SOI-02, Owen Clarke (Card Servicing API Application Lead) and Victor Chen (Debit Card Management Platform Lead), with named confirmations; some statements are attributed to the section's authorities collectively, which is kept where cited. The statement of what Digital Banking can provide is made under those authorities, and no Digital Banking representative is named. SOI-03: Maya Shah (business decision, refinement authorization); Sofia Bennett, Senior Manager, Debit Card Servicing Operations (servicing input). SOI-04: control functions collectively, "preliminary control-function guidance, not formal control approval". Proposes and approves no target design. Its line "the refinement itself has not been applied" predates the refinement (REF-09) | SRC-26 |
| REF-33 | [soi-03-refinement-verification.md](../../../enterprise-inputs/changes/CR-2026-0147/soi-03-refinement-verification.md) | Elena Park, Senior Business Analyst, Digital Banking (relayed) | Client change evidence | Business-content verification of AC16 and AC17: Passed; no full-package comparison | SRC-27 |
| REF-34 | [soi-03-package-comparison.md](../requirements-change-verification/soi-03-package-comparison.md) | Main agent (delivery analysis) | Other delivery context | Package comparison that Maya Shah accepted as sufficient for condition 2 (REF-09). Not client evidence in itself | — |

Diagrams: [target-context-diagram.md](target-context-diagram.md), [target-interaction-diagram.md](target-interaction-diagram.md). Separate decision records: none created; AD-01 is a candidate.

**Not applied:** the intake and requirements-stage templates, standards and guidance (they govern earlier activities), and `enterprise-inputs/changes/CR-2026-0193/` (a different change).

## 23. Review and approval

| Field | Value |
|---|---|
| Review route | Digital Architecture Review ([REF-18](#22-supporting-references); [REF-11](#22-supporting-references)) |
| Reviewer / review group | Not yet established. Daniel Mercer and Aisha Rahman coordinate participation; a named reviewer is not required before scheduling ([REF-11](#22-supporting-references)) |
| Review outcome | Not reviewed |
| Conditions | None recorded. The agreement on conditional verification that REF-32 describes is not granted (SOI-09) |
| Architecture approval | None recorded. The document owner cannot self-approve ([REF-18](#22-supporting-references)). REF-32 "does not approve the Solution Design" |
| Control assessments | None recorded. REF-32 SOI-04 is preliminary guidance, not formal assessment |

## History

- 2026-12-03: Created (New pass, workflow draft 0.1). The template's 23 sections are followed in order. Sources REF-01 to REF-31 registered. DRV-01 to DRV-09; SCON-01 to SCON-03; SASM-01; AD-01 to AD-07 (all Proposed; AD-01 an ADR candidate); no TCMP; TIF-01 and TIF-02 (both conditional); TR-01 to TR-10; RSK-01 to RSK-07. Current-state gaps dispositioned (section 6.1); CS-02 differs from the current-state triage (XA-01). Working readiness: Not ready for architecture review. Clarifications SOI-01 to SOI-04 raised.
  - Placement note: current-state gap dispositions are in section 6.1, because the template has no dedicated home and section 6 covers current-state context.
- 2026-12-04: Revision pass (workflow draft 0.2), the workflow's single revision.
  - **Inputs since 0.1:**
    - [solution-design-clarification.md](../../../enterprise-inputs/changes/CR-2026-0147/solution-design-clarification.md), registered as REF-32;
    - [soi-03-refinement-verification.md](../../../enterprise-inputs/changes/CR-2026-0147/soi-03-refinement-verification.md) (REF-33);
    - the updated [business-acceptance.md](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md) (REF-09);
    - the accepted requirements refinement F01-S01-AC16 and AC17 (REF-22);
    - the current-state artifacts refreshed 2026-12-04.

    Governing material is unchanged.
  - **Evidence accepted:** each statement used is attributed in REF-32 to a role authoritative for it: the designated representatives for SOI-01 and SOI-02, Maya Shah for SOI-03, and the control functions for SOI-04 (preliminary). Collective attributions and the two out-of-scope statements (Digital Banking capability; operational ownership) are cited with their qualifiers.
  - **Reassessed:** sections 2 to 7, 9 to 12, 14 to 23. Section 8 changed only in description. Section 13 changed only for the AD-05 consequences.
  - **Added:**
    - DRV-10; SCON-04, SCON-05; TIF-03; TR-11; RSK-08;
    - REF-32 to REF-34; Card Servicing Operations as an operational participant (not a component);
    - open items SOI-08 to SOI-11 (in the open-items file).
  - **Superseded positions** (quoted; full prior text in Git commit `a869b44`):
    - Readiness: "Not ready for architecture review". Cause: SOI-01 to SOI-03 answered; SOI-03 decided and accepted as AC16 and AC17.
    - Summary, main open conditions: "Three clarifications must be answered before this design can go to Digital Architecture Review: the servicing context the replacement operations assume, and whether they return their outcome in-session (SOI-01, CS-01); what a digital consumer can learn from the operations, and whether lost/stolen partial failures reach operational follow-up without the assisted application (SOI-02, CSG-004, CS-02); what the customer should be told about the existing card when a lost/stolen request is not accepted, which is a business decision for Maya Shah (SOI-03, CSG-005)." Cause: REF-32.
    - CMP-04 impact: "Reused unchanged [Conditional: SOI-01] … Becomes Modified if the servicing context cannot be supplied at the API level". Cause: REF-32 SOI-01 (Victor Chen: no new core replacement capability).
    - IF-02 and IF-03 replacement-operation styles: "[Conditional: SOI-01]". Cause: REF-32 (Accepted returned within the initiating interaction).
    - AD-01, unresolved conditions: "SOI-01: if the servicing context cannot be supplied at API level, CMP-04 operations change on the same path (CMP-04 → Modified)". Cause: REF-32 SOI-01.
    - AD-02, unresolved conditions: "SOI-02 sets the outcome set to translate". Cause: REF-32 SOI-02.
    - AD-03, unresolved conditions: "SOI-01 (eligibility operation in contract scope); SOI-02 (damaged disclosure). If eligibility cannot be exposed, AD-03/B". Cause: REF-32 SOI-01; damaged disclosure moved to SOI-08 because REF-32 does not address SOI-02 (a).
    - AD-04, recommended direction: "AD-04/A, with AD-04/C if SOI-02 supports it". Unresolved conditions: "SOI-01: if outcomes are not returned in-session, AD-04/B. SOI-02: inquiry fitness for AD-04/C". Cause: REF-32. AD-04/B is not needed; inquiry is fit only for recorded, identifiable requests, so AD-04/C moves to detailed interface design.
    - AD-05, recommended direction: "AD-05/A". Rationale: "Meets the requirements as written without asserting a state the platform does not guarantee". Unresolved conditions: "SOI-03: if Maya Shah requires status communication, AD-05/B. SOI-02: if follow-up depends on the assisted application, AD-05/C". Cause: AC16 and AC17 now require a confirmed-unusable branch, and REF-32 confirms that such cases require operational follow-up through a referral whose digital integration is open. The direction is now AD-05/B with AD-05/C.
    - AD-05 options: /A "rely on servicing operational follow-up for partial failures"; /B "Adds a business commitment the requirements do not make (CSG-005) … Only if Maya Shah requires status communication (SOI-03)"; /C "Needed only if follow-up today depends on the assisted application directing it (SOI-02) … whose owner and interface are not established (CSG-003)". Cause: as above.
    - AD-06/A trade-off: "Simplest. Contradicts no evidence for damaged, but for lost and stolen the session alone 'has not been approved as sufficient' (REF-13); this risks redesign." Cause: REF-32 SOI-04 rules it out.
    - AD-07, unresolved conditions: "SOI-01: if the address forms part of the servicing context, it also moves in the request". Cause: REF-32 (delivery information is in the servicing context, obtained through the established servicing process; who supplies it is detailed interface design).
    - Gap dispositions:
      - CS-01: "Holds decision — AD-01, AD-03, AD-04".
      - CS-02: "Holds decision — AD-05" (differing from the triage).
      - CSG-004: "Holds decision — AD-02, AD-04".
      - CSG-005: "Holds decision — AD-05".

      Cause: REF-32 SOI-01 to SOI-03; the current-state triage of 2026-12-04. All dispositions now agree with the triage.
    - TR-02, TR-04 and TR-06 open item: "SOI-01". TR-03 and TR-05: "SOI-02". TR-07: "SOI-02". TR-08: "SOI-02, SOI-03; XA-03". Cause: REF-32; AC16 and AC17.
    - RSK-01: "The Card Servicing API adaptation proves larger than expected, or requires platform change (CS-01)". RSK-04: "… no operational follow-up … SOI-02, SOI-03". Cause: REF-32.
    - Section 21, rollout: "Releasing scenarios in stages … is not proposed" (unchanged). Section 21, sequencing: "(and any platform change) … The SOI-01 answer sets the size of this dependency." Cause: REF-32.
