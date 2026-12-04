# Solution Design (Provisional): CR-2026-0147 — Enable customers to request replacement of an existing debit card through digital banking

> Provisional working draft prepared by the target-state-solution-design workflow for the design
> owner and the client's architecture-review process. Not reviewed, not approved, not endorsed by
> the design owner and not control-assessed unless section 23 records client evidence of it.
> Proposed decisions are proposals.

**Classification:** Moderate digital-channel enhancement ([intake-record.md — Initial change classification](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); rationale in [client-clarifications.md](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#initial-classification-rationale))
**Governing template:** [solution-design-template.md](../../../enterprise-inputs/templates/solution-design-template.md) (applicability: "established for Moderate digital-channel enhancements"; confirmed for this change by the Client Delivery Lead in [solution-assessment-start.md](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-start.md))
**Readiness (working):** Not ready for architecture review — see [solution-readiness.md](solution-readiness.md)
**Open items:** see [solution-open-items.md](solution-open-items.md) · clarification cycle: Clarifications raised 2026-12-03
**Last updated:** 2026-12-03

All keys (REF, DRV, SCON, SASM, AD, TCMP, TIF, TR, RSK, SOI, XA) are workflow keys, not client identifiers. CMP, IF, CON, ASM, RIM and CSG keys are those of the [current-state assessment](../current-state/current-state-assessment.md). CS-01 to CS-06 are client gap IDs and are kept exactly. Requirement keys (F01, FB, BR, F01-S01-ACn), discovery keys (RD-nn) and review keys (IR-001-…) are delivery workflow keys from earlier activities. The client has accepted workflow keys for traceability in this file-based exercise and asked that no external work-management IDs be invented ([REF-10](#22-supporting-references)).

> The labels, statuses, dispositions and readiness terms below are owned by the target-state-solution-design workflow. They are not client-defined policy or terminology.

Statement labels: `[Requirement: key]` accepted business requirement; `[Fact: REF-nn]` current-state fact resting on a client source; `[Constraint: CON-nn | SCON-nn]`; `[Assumption: SASM-nn]`; `[Proposed: AD-nn]` the workflow's recommendation for the design owner; `[Open: SOI-nn]`; `[Conditional: SOI-nn]` a design element that depends on an open item. Component impacts: *Reused unchanged*, *Modified*, *New*, *Unresolved*. Interface impacts: *Reused*, *Enhanced*, *New*, *Unresolved*.

## 1. Document control

| Field | Value |
|---|---|
| Change reference | CR-2026-0147 ([intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)) |
| Design owner | Aisha Rahman, Solution Architect, Digital Banking ([REF-11](#22-supporting-references)) |
| Version | Workflow draft 0.1 (workflow draft number, not a client version) |
| Status | Provisional — not reviewed. Prepared by the workflow; Aisha Rahman's position on its contents is not recorded. |
| Review history | None recorded |
| Approvals | None recorded |

## 2. Executive / solution summary

CR-2026-0147 adds a debit-card replacement journey for damaged, lost and stolen cards to the existing authenticated digital-banking experience [Requirement: [FB-01](../requirements/feature.md#high-level-functional-requirements)]. Replacement exists today only as an assisted-servicing capability. Its four servicing operations are implemented on the Debit Card Management Platform behind the Card Servicing API, and only approved servicing consumers can use them. The Digital Banking Experience API is not one of those consumers [Fact: REF-13].

**Proposed approach.** The approach reuses the platform's existing replacement operations rather than rebuilding them. The Card Servicing API gains a digital-consumer contract and servicing-context handling for those operations, and the Experience API becomes an approved consumer of it (AD-01). The Experience API orchestrates the journey. It translates servicing outcomes into customer-safe outcomes so that staff-oriented information never reaches the channel (AD-02). It asks the platform for eligibility before the customer reviews the request (AD-03). It reports "successfully submitted" only when the platform returns Accepted, which for lost/stolen guarantees the existing card is already unusable (AD-04). Every other outcome follows the "could not be completed digitally" path to assisted servicing. The design never shows a lost/stolen card as still usable after an unsuccessful request (AD-05). It includes an additional-verification point whose use per scenario is for formal control assessment to determine (AD-06). The delivery destination comes from the authoritative maintained address (AD-07). Card status, eligibility and fulfillment remain with their current systems of record. Assisted servicing is unchanged.

**Main open conditions.** Three clarifications must be answered before this design can go to Digital Architecture Review:
- the servicing context the replacement operations assume, and whether they return their outcome in-session (SOI-01, CS-01);
- what a digital consumer can learn from the operations, and whether lost/stolen partial failures reach operational follow-up without the assisted application (SOI-02, CSG-004, CS-02);
- what the customer should be told about the existing card when a lost/stolen request is not accepted, which is a business decision for Maya Shah (SOI-03, CSG-005).

Formal control applicability (SOI-04, CS-05) can stay open into review as an explicit control matter.

## 3. Business context and objectives

Carried forward from the accepted package by key, without reinterpretation.

- **Problem and objective:** customers have limited self-service options for replacing a debit card. The objective is to let more customers complete an eligible replacement request digitally without assisted servicing, while assisted service is kept for situations that cannot be completed digitally [Requirement: [F01 — Business context, Feature objective](../requirements/feature.md#business-context--problem)]. No success indicator or measurable target is recorded, and none is assumed.
- **Accepted package:** feature F01 and story F01-S01 with acceptance criteria AC1, AC2, AC4, AC5 and AC7 to AC15 ([feature.md](../requirements/feature.md), [user-stories.md](../requirements/user-stories.md)). Maya Shah, accountable business/product owner, accepted it as sufficient for solution assessment. Her acceptance is not architecture, control, UX or solution-design approval [Fact: REF-09].
- **Business authority for design-driven changes:** Maya Shah [Fact: REF-10]. Requirements are authoritative for business intent [Constraint: SCON-03].
- **Positions bearing on design:** the lost/stolen invariant [Requirement: [BR-04](../requirements/feature.md#business-rules)]. For requirements purposes, "successfully submitted" and "accepted" describe the same business boundary, and the internal sequence is not decomposed [Requirement: BR-04, note]. Maya Shah places "any later distinction among receipt, validation, acceptance or processing" in subsequent solution work [Fact: REF-09 — C02]. Section 7 and AD-04 address this.
- **Deferred items carried in:** RD-08 (additional impacted systems; this design contributes, see XA-05); RD-09 (control implications; see SOI-04); RD-15 (exact assisted channel, wording and presentation); RD-20 (later-identified next steps). Also IR-001-C01 (damaged-card wording; see XA-02), IR-001-C02 (submission versus acceptance; see AD-04, XA-04) and IR-001-C03 (identifiers; no design consequence). IR-001-D01 to D03 are domain observations with no architecture consequence identified ([review-findings-tracker.md](../requirements/review-findings-tracker.md)).

## 4. Scope and exclusions

**Solution scope:** the digital replacement journey for the three supported scenarios [Requirement: BR-01]. It covers card and reason selection, eligibility, review with existing-card treatment and delivery destination, submission, confirmation, and the "could not be completed digitally" outcomes, plus the enterprise integration changes needed to reach the existing replacement servicing operations.

**Exclusions as established** [Requirement: [F01 — Out of scope](../requirements/feature.md#out-of-scope)]: new-card applications; credit cards; expiry/renewal; business-banking debit cards; temporary suspension; card location; status-only lost/stolen reporting; address change within the journey; new or redefined card products.

**Solution-level exclusions (proposed):** no change to the assisted-servicing application (CMP-08) or its path (IF-08). No change to fulfillment (CMP-05, IF-05). No change to the platform's replacement operations unless SOI-01 requires it [Conditional: SOI-01]. No authoritative copy of card status, eligibility or fulfillment status in Digital Banking [Constraint: CON-01]. Fulfillment status and delivery timeframe are not presented, because the requirements call for neither [Requirement: [F01-S01-AC12](../requirements/user-stories.md#acceptance-criteria)].

**Material difference from accepted business scope:** none proposed. Three requirement tensions are recorded without changing scope: XA-02 (damaged-card disclosure), XA-03 (lost/stolen partial failure) and XA-04 (submission boundary).

## 5. Requirements and traceability

Trace: CR-2026-0147 → F01 → F01-S01 → acceptance criteria → solution elements. Acceptance criteria are grouped, not copied. Diagram journeys J1 and J2 are in [target-interaction-diagram.md](target-interaction-diagram.md).

| TR | Requirement reference | Realized by | Governing AD | Open item |
|---|---|---|---|---|
| TR-01 | Card and reason identification: [FB-01](../requirements/feature.md#high-level-functional-requirements), [FB-04](../requirements/feature.md#high-level-functional-requirements), [AC2, AC5](../requirements/user-stories.md#acceptance-criteria) | CMP-01, IF-01 (existing card information), CMP-02, IF-02 (existing card inquiry), CMP-03, IF-03, CMP-04; J1 | AD-02 | None |
| TR-02 | Eligibility, routing without bypass: [BR-02](../requirements/feature.md#business-rules), [AC9, AC10](../requirements/user-stories.md#acceptance-criteria) | CMP-02, IF-02 (enhanced: eligibility assessment), CMP-03, IF-03, CMP-04; J1 | AD-01, AD-03 | SOI-01 |
| TR-03 | Review before submission: [FB-04](../requirements/feature.md#high-level-functional-requirements), [BR-05](../requirements/feature.md#business-rules) pre-submission content, [AC11](../requirements/user-stories.md#acceptance-criteria) | CMP-01, CMP-02, TIF-01 or existing path → CMP-06 (destination); eligibility response (existing-card treatment); J1 | AD-03, AD-07 | SOI-02 (damaged-card disclosure), SOI-05; XA-02 |
| TR-04 | Successful-submission confirmation: [FB-02](../requirements/feature.md#high-level-functional-requirements), [BR-05](../requirements/feature.md#business-rules) confirmation content, [AC1, AC12](../requirements/user-stories.md#acceptance-criteria) | CMP-01, CMP-02, IF-02 (enhanced: replacement operation), CMP-03, IF-03, CMP-04; IF-05 → CMP-05 (fulfillment, reused); J2 | AD-04 | SOI-01 |
| TR-05 | Damaged existing-card treatment: [FB-05](../requirements/feature.md#high-level-functional-requirements), [BR-04](../requirements/feature.md#business-rules), [AC7](../requirements/user-stories.md#acceptance-criteria) | CMP-04 (damaged-card replacement operation, reused); J2 | AD-01 | SOI-02; XA-02 |
| TR-06 | Lost/stolen invariant: [BR-04](../requirements/feature.md#business-rules), [AC8, AC15](../requirements/user-stories.md#acceptance-criteria) | CMP-04 (lost/stolen replacement operation and its acceptance guarantee, reused), CMP-02 outcome translation, CMP-01; J2 | AD-04, AD-05 | SOI-01 |
| TR-07 | Could not be completed digitally: [FB-03](../requirements/feature.md#high-level-functional-requirements), [BR-03](../requirements/feature.md#business-rules), [AC4, AC10, AC13](../requirements/user-stories.md#acceptance-criteria) | CMP-02 (customer-safe outcome translation), CMP-01 (guidance to assisted servicing); J1, J2 | AD-02, AD-04 | SOI-02 |
| TR-08 | Prompt assisted service for lost/stolen; unsuccessful lost/stolen handling: [BR-03](../requirements/feature.md#business-rules), [AC14](../requirements/user-stories.md#acceptance-criteria) | CMP-01, CMP-02; assisted servicing as destination (CMP-08, unchanged); J2 | AD-05 | SOI-02, SOI-03; XA-03 |
| TR-09 | Authenticated customer; lost and stolen not assumed to share control requirements: [BR-02](../requirements/feature.md#business-rules) first condition, [BR-01](../requirements/feature.md#business-rules) | CMP-07, IF-07 (reused), TIF-02 (conditional verification), CMP-02 (identity context to servicing); J1, J2 | AD-06 | SOI-04 |
| TR-10 | Human-assisted servicing remains available: [F01 — Scope](../requirements/feature.md#scope), [Constraint: CON-08] | CMP-08, IF-08, IF-03 (reused unchanged) | AD-01 | None |

Every story in the package (F01-S01) appears. Requirements with no architectural consequence: the exclusions in section 4; the exact assisted channel, wording and presentation (RD-15, later UX activity); later-identified confirmation next steps (RD-20; CS-04 becomes relevant only if one needs fulfillment status).

## 6. Current-state context

Summary of what shapes the design. Inventories, flows and gap register are in the current-state artifacts and are not restated: [assessment](../current-state/current-state-assessment.md), [components](../current-state/current-state-components.md), [interfaces](../current-state/current-state-interfaces.md), [context diagram](../current-state/current-state-context-diagram.md), [flow diagram](../current-state/current-state-flow-diagram.md), [readiness](../current-state/current-state-readiness.md).

- No end-to-end digital replacement journey exists, and replacement today is primarily assisted [Fact: REF-12]. Digital Banking displays the customer's debit cards through CMP-01 → CMP-02 → CMP-03 → CMP-04 (IF-01 to IF-03), synchronously [Fact: REF-12].
- The platform (CMP-04) is the system of record for card status and, with established servicing processes, for restrictions [Constraint: CON-01] [Constraint: CON-02]. It supports four replacement operations: eligibility assessment, damaged-card replacement, lost/stolen-card replacement and replacement request inquiry. These are implemented behind the Card Servicing API (CMP-03) and available only to the assisted-servicing application (CMP-08, IF-08) [Fact: REF-13] [Constraint: CON-09].
- The Experience API has card-inquiry access but no approved access to replacement operations. The operations assume servicing context "not identical to the authenticated customer context currently supplied by Digital Banking". The current contract and access arrangements "are not sufficient to support CR-2026-0147 directly from Digital Banking without further work". Digital consumption "would require an enhancement or adaptation of its consumer-facing contract and servicing-context handling", which the client records as "a confirmed current capability gap, not a decision about how the target architecture should address it" [Fact: REF-13] (Owen Clarke for the contract statements).
- Lost/stolen replacement is a coordinated servicing operation. The platform evaluates servicing conditions, makes the card unusable, accepts the request, then initiates fulfillment separately. It never returns successful acceptance unless the card has been made unusable. A non-Accepted outcome does not guarantee the card is still usable. Where the card was made unusable but acceptance failed, the assisted process directs the case to operational follow-up [Fact: REF-13] (Victor Chen).
- Outcomes fall into four categories: Accepted, Eligibility restriction, Validation failure, Technical failure. The model is designed around assisted servicing, and some information in it is meant for trained staff. A technical failure does not guarantee the consumer can infer the final state [Fact: REF-13] (Owen Clarke; CSG-004 participants).
- Customer Profile Service (CMP-06) is authoritative for the maintained address, which the existing servicing process obtains synchronously (IF-06). The calling component and any Digital Banking path to it are not established [Constraint: CON-03] [Fact: REF-12].
- The authenticated customer/session context is available to the Experience API. An existing identity framework supports additional verification for selected sensitive activities. For lost and stolen, the existing session alone "has not been approved as sufficient" (preliminary, not approval) [Fact: REF-13].
- Card Platform and Card Fulfillment have production monitoring and support ownership. Digital Banking has none for this journey [Fact: REF-12].

### 6.1 Current-state gap dispositions

Design dispositions of the current-state gap register ([assessment §8](../current-state/current-state-assessment.md#8-current-state-evidence-gaps); triage in [readiness §3](../current-state/current-state-readiness.md#3-gap-triage)). No gap is treated as closed.

| Gap | Current-state triage | Design disposition | Detail |
|---|---|---|---|
| CS-01 | Resolve before dependent decision | **Holds decision** — AD-01, AD-03, AD-04 | It is not known what servicing context the operations assume, whether it can be supplied for a digital customer through the adapted Card Servicing API contract, and whether outcomes return in-session. *If supplied at API level:* CMP-04 is reused unchanged. *If not:* the platform operations change (CMP-04 Modified) on the same path. *If outcomes are not returned in-session:* AD-04/B applies. SOI-01. |
| CS-02 | May continue into a later activity | **Holds decision** — AD-05 | Differs from the current-state triage. The triage was right that detailed recovery semantics can wait. The design, however, depends on one recovery point: whether a partial failure from a non-assisted consumer reaches operational follow-up. Today the assisted process directs that follow-up [Fact: REF-13]. *If follow-up does not depend on the consumer:* AD-05/A stands. *If it does:* a hand-off is needed (AD-05/C). The remaining detail stays in a later activity, and the details "should not be invented" [Constraint: SCON-02]. SOI-02; XA-01. |
| CS-03 | May continue into a later activity | **Later activity** | Detailed interface design and RD-15 refinement. The design routes every eligibility restriction to assisted servicing without distinguishing restriction types, which BR-03 does not require. |
| CS-04 | May continue into a later activity | **Later activity** | RD-20 later servicing/UX work and detailed interface design. No fulfillment status is used. |
| CS-05 | Resolve before dependent decision | **Holds decision** — AD-06 | Formal scenario-specific verification, authorization, audit and privacy applicability. AD-06 accommodates the plausible outcomes without changing the architecture's shape. SOI-04 (control assessment); it may remain open into review as an explicit control matter ([REF-16](#22-supporting-references) Controls). |
| CS-06 | May continue into a later activity | **Later activity** | Servicing input and UX refinement under RD-15. The design shows the maintained address and does not change it. |
| CSG-001 | May continue into a later activity (before approval) | **Holds decision** — AD-07 | Whether an existing Digital Banking path to the maintained address exists determines whether it is reused or TIF-01 is introduced. Whether the address forms part of the servicing context the operations need is covered by SOI-01. SOI-05. |
| CSG-002 | May continue into a later activity | **Later activity** | Detailed interface design, and control assessment where SOI-04 needs it. |
| CSG-003 | May continue into a later activity | **Later activity** | Dependency and ownership identification. No change to CMP-08 is proposed. If SOI-02 shows partial-failure follow-up depends on it, it becomes relevant to AD-05/C. |
| CSG-004 | Resolve before dependent decision | **Holds decision** — AD-02, AD-04 | The outcome set and supporting information under a digital-consumer contract, and whether replacement request inquiry can establish the final state after a technical failure. *If inquiry is fit:* AD-04/C extends AD-04/A. *If not:* AD-04/A stands alone. SOI-02. |
| CSG-005 | Resolve before dependent decision | **Holds decision** — AD-05 | Business treatment of a lost/stolen request that is not accepted when the card may already be unusable. Each answer is accommodated by AD-05/A or /B (or /C with SOI-02). SOI-03 (business decision, Maya Shah). |

No gap is dispositioned *Could invalidate*. The basis is the designated representative's statement that digital consumption requires "enhancement or adaptation" of the existing interface, which describes an adaptation path rather than an absence of capability [Fact: REF-13]. SOI-01 tests that basis.

## 7. Proposed solution

All content in this section is proposed unless labelled otherwise.

### 7.1 Architectural drivers

| DRV | Driver | Basis |
|---|---|---|
| DRV-01 | An eligible customer completes a damaged, lost or stolen replacement request within the existing authenticated digital-banking experience, without assisted servicing | [Requirement: FB-01], [Requirement: FAC-1](../requirements/feature.md#feature-acceptance-conditions), [Requirement: BR-01] |
| DRV-02 | Card status and servicing restrictions stay authoritative in the card-servicing environment; the channel neither holds authoritative status nor duplicates eligibility rules | [Constraint: CON-01], [Constraint: CON-02], [Requirement: BR-02], [Requirement: AC10] |
| DRV-03 | Lost/stolen: accepted means the card is unusable, never shown as accepted while usable; a non-Accepted outcome does not guarantee the card is usable | [Requirement: BR-04], [Requirement: AC8, AC15], [Fact: REF-13] |
| DRV-04 | Truthful, customer-safe outcomes: no "submitted" unless it succeeded; no internal or technical detail exposed; prompt assisted service for lost/stolen | [Requirement: BR-03], [Requirement: AC4, AC13, AC14], [Fact: REF-13] (staff-oriented outcome information) |
| DRV-05 | Replacement operations exist but are restricted to approved servicing consumers and assume a servicing context Digital Banking does not supply | [Constraint: CON-09], [Constraint: CON-06], [Fact: REF-13] |
| DRV-06 | Existing organizational control expectations apply; scenario-specific sufficiency is not yet assessed, and lost/stolen is not approved on the session alone | [Constraint: SCON-01], [Fact: REF-13], [Requirement: BR-01] |
| DRV-07 | Delivery destination comes from the authoritative maintained address; no address change in the journey | [Constraint: CON-03], [Requirement: BR-05], [Requirement: F01 — Out of scope] |
| DRV-08 | Assisted servicing remains available and unchanged in role; existing products and servicing model | [Constraint: CON-08], [Constraint: CON-07] |
| DRV-09 | Digital Banking reaches card capabilities through the Experience API layer; fulfillment is asynchronous downstream | [Constraint: CON-05], [Constraint: CON-04] |

### 7.2 Target behaviour, end to end

Diagrams: [target-context-diagram.md](target-context-diagram.md), [target-interaction-diagram.md](target-interaction-diagram.md).

**J1 — Start, eligibility and review.**
1. The customer, already authenticated (IF-07, reused), starts the journey in the Digital Banking Channel (CMP-01).
2. The customer selects one of their debit cards. Card information comes over the existing inquiry path (IF-01 → IF-02 → IF-03) as today.
3. The customer selects damaged, lost or stolen.
4. The channel asks the Experience API (CMP-02) for eligibility. CMP-02 calls the platform's replacement eligibility assessment through the Card Servicing API digital-consumer contract (IF-02 enhanced → IF-03), passing the authenticated customer identity context and the servicing context the contract requires [Proposed: AD-01, AD-03] [Conditional: SOI-01].
5. If the outcome is an eligibility restriction or validation failure, CMP-02 translates it into a customer-safe "cannot be completed digitally" outcome, and the channel gives next-step guidance to assisted servicing [Proposed: AD-02].
6. If the card is eligible, CMP-02 obtains the delivery destination from the maintained address, which is authoritative in CMP-06 [Proposed: AD-07] [Conditional: SOI-05].
7. The channel presents the review: card, reason, existing-card treatment for the reason, and delivery destination. For damaged cards, whether a servicing condition would disable the card depends on what eligibility assessment can return [Open: SOI-02].
8. For lost and stolen, an additional-verification point sits before submission. Whether it is used for each scenario is set by formal control assessment [Proposed: AD-06] [Conditional: SOI-04].

**J2 — Submission and outcome.**
1. The customer confirms.
2. CMP-02 invokes the platform's damaged-card or lost/stolen-card replacement operation through CMP-03 (IF-02 enhanced → IF-03). The platform re-evaluates servicing conditions at submission, and the channel relies on no earlier result [Proposed: AD-03] [Assumption: SASM-01].
3. **Accepted:** the channel shows the successful-submission confirmation with the BR-05 content. For lost/stolen, Accepted already guarantees the card has been made unusable, so the confirmation states it is no longer usable [Proposed: AD-04] [Fact: REF-13]. The platform initiates fulfillment as today (IF-05). Nothing about fulfillment status is presented.
4. **Eligibility restriction or validation failure:** the request could not be completed digitally, and the customer gets guidance to assisted servicing. Nothing says it was submitted [Proposed: AD-04].
5. **Technical failure:** the same customer outcome as step 4. The design does not claim the request was submitted [Requirement: AC13]. It does not infer the final state [Fact: REF-13]. If replacement request inquiry proves able to establish the final state, CMP-02 may check before answering [Conditional: SOI-02] (AD-04/C).
6. **Lost/stolen, any non-Accepted outcome:** the channel does not say the existing card is still usable. It gives guidance that enables prompt assisted service [Requirement: AC14] [Proposed: AD-05]. What the customer is told about the card's status is a business decision [Open: SOI-03]. Whether the case reaches operational follow-up without the assisted application is open [Open: SOI-02].

The design's working definition of the C02 boundary: the "successful submission" that the requirements treat as acceptance is the platform's Accepted outcome. No separate "received" or "processing" state is shown to the customer [Proposed: AD-04]. See XA-04.

### 7.3 Responsibilities of the major participating components

| Component | Target responsibility in this change |
|---|---|
| CMP-01 Digital Banking Channel | Hosts the journey: card and reason selection, review, verification step where required, confirmation, and guidance when the request cannot be completed digitally. Presents only customer-safe outcomes. Holds no authoritative status and applies no eligibility rules. |
| CMP-02 Digital Banking Experience API | Orchestrates the journey for the channel. Consumes the Card Servicing API digital-consumer contract with the customer's identity context. Translates servicing outcomes into customer-safe outcome classes and withholds staff-oriented information. Obtains the delivery destination. Records customer-initiated replacement actions as the audit expectations require (SOI-04). Holds no persistent replacement state. |
| CMP-03 Card Servicing API | Exposes eligibility assessment and damaged and lost/stolen replacement to an approved digital consumer, through a contract and servicing-context handling suited to an authenticated digital customer (scope per SOI-01). Remains the single enterprise interface to the operations. |
| CMP-04 Debit Card Management Platform | Unchanged role. It evaluates eligibility and restrictions, executes replacement with its existing card treatment and lost/stolen guarantee, and initiates fulfillment [Conditional: SOI-01]. |
| CMP-06 Customer Profile Service | Unchanged. Remains the authoritative source of the maintained address read for review and confirmation. |
| CMP-07 Enterprise Identity Service | Unchanged authentication. Provides additional verification for the scenarios formal assessment requires, through the existing framework capability (SOI-04). |
| CMP-05, CMP-08 | Unchanged: fulfillment downstream of acceptance; assisted servicing as the destination for requests that cannot be completed digitally. |

## 8. Solution architecture diagrams

**Diagram set and basis.** For CR-2026-0147 the client requires at minimum a solution context diagram and a solution interaction/data-flow diagram ([solution-assessment-start.md — Required architecture diagrams](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-start.md#required-architecture-diagrams)). The template mandates no notation ([REF-14](#22-supporting-references)).

| Client-required view | File | What it shows |
|---|---|---|
| Solution context diagram | [target-context-diagram.md](target-context-diagram.md) | The digital-banking capability, the existing systems and services involved, external boundaries, and each existing, proposed and conditional integration with its impact |
| Solution interaction/data-flow diagram | [target-interaction-diagram.md](target-interaction-diagram.md) | Runtime interactions and information movement for J1 (start, eligibility, review) and J2 (submission and outcome, with outcome branches and conditional segments) |

The diagram files hold the only copy of the Mermaid source.

## 9. Component impacts

Impacted-component / dependency inventory (template supporting output). Names are as the evidence gives them; owners are as recorded in [REF-12](#22-supporting-references) and [REF-11](#22-supporting-references).

| Key | Name | Impact | Target responsibility | Nature of change | Responsible application / team (as recorded) | Dependency relationship | Governing AD | Open items |
|---|---|---|---|---|---|---|---|---|
| CMP-01 | Digital Banking Channel | Modified | Section 7.3 | New customer journey; outcome presentation; conditional verification step | Digital Banking Engineering | Depends on CMP-02, CMP-07 | AD-02, AD-04, AD-05, AD-06 | SOI-03, SOI-04 |
| CMP-02 | Digital Banking Experience API | Modified | Section 7.3 | New replacement orchestration and outcome translation; new consumer of replacement operations; delivery-destination retrieval; audit | Digital Banking Services | Depends on CMP-03; CMP-06 (TIF-01 or existing path) | AD-01, AD-02, AD-03, AD-04, AD-07 | SOI-01, SOI-02, SOI-05 |
| CMP-03 | Card Servicing API | Modified | Section 7.3 | Digital-consumer contract, consumer access and servicing-context handling for replacement operations; detailed scope not established | Card Technology; designated representative Owen Clarke | Depends on CMP-04 | AD-01 | SOI-01, SOI-07 |
| CMP-04 | Debit Card Management Platform | Reused unchanged [Conditional: SOI-01] | Section 7.3 | None proposed. Becomes Modified if the servicing context cannot be supplied at the API level | Card Platforms; designated representative Victor Chen | Initiates CMP-05 | AD-01 | SOI-01, SOI-02 |
| CMP-05 | Card Fulfillment Service | Reused unchanged | Fulfillment after acceptance | None | Card Operations Technology | Downstream of CMP-04 (IF-05) | — | None (CS-04 later activity) |
| CMP-06 | Customer Profile Service | Reused unchanged | Authoritative maintained address | None to the service. A new consumer relationship from CMP-02 may be needed (TIF-01); whether that needs consumer-access change on CMP-06 is not established | Customer Platforms | Read by CMP-02 | AD-07 | SOI-05 |
| CMP-07 | Enterprise Identity Service | Unresolved | Authentication (unchanged); additional verification where required | Depends on formal control assessment, and on whether the "existing identity framework" in REF-13 is provided by CMP-07, which the evidence does not state | Identity & Access Engineering (no named lead) | Supplies identity context to CMP-01 | AD-06 | SOI-04 |
| CMP-08 | Existing card-servicing tooling (assisted servicing) | Reused unchanged | Destination for requests that cannot be completed digitally | None | Not established (CSG-003) | Uses CMP-03 (IF-08) | AD-01, AD-05 | SOI-02 (follow-up dependency); unresolved ownership CSG-003 |

No new component (TCMP) is proposed. AD-02/B, a dedicated replacement service, was considered and not recommended.

## 10. Integration and interface impacts

Interface inventory (template supporting output). This is not an interface specification.

| Key | Source → Target | Purpose | Impact | Interaction style | Significant behaviour | Governing AD | Open items |
|---|---|---|---|---|---|---|---|
| IF-01 | CMP-01 → CMP-02 | Card information (existing); replacement journey requests (new) | Enhanced | Synchronous request/response (established, REF-12) | Returns customer-safe outcome classes only | AD-02, AD-04 | — |
| IF-02 | CMP-02 → CMP-03 | Card inquiry (existing); eligibility assessment and damaged and lost/stolen replacement under a digital-consumer contract (new) | Enhanced | Established synchronous for inquiry (REF-12). For replacement operations, synchronous is proposed (AD-04/A) [Conditional: SOI-01] | Carries customer identity context and the required servicing context; returns the digital-consumer outcome set (SOI-02). Replacement request inquiry is added only under AD-04/C | AD-01, AD-03, AD-04 | SOI-01, SOI-02, SOI-07 |
| IF-03 | CMP-03 → CMP-04 | Card information; the existing replacement operations | Reused [Conditional: SOI-01] | Synchronous for "relevant existing operations" (REF-12); for replacement operations not stated | Lost/stolen acceptance guarantee; four outcome categories (REF-13) | AD-01 | SOI-01 |
| IF-05 | CMP-04 → CMP-05 | Fulfillment initiation | Reused | Asynchronous (established) | Not reversed by fulfillment failure for lost/stolen (REF-13) | — | — |
| IF-06 | Existing servicing process → CMP-06 | Maintained address for servicing/fulfillment | Reused | Synchronous (established) | Calling component not established | AD-07 | SOI-01 (whether the address is part of the servicing context), SOI-05 |
| IF-07 | CMP-07 → CMP-01 | Authentication and identity/session context | Reused | Not established (CSG-002) | Context propagates to CMP-02 and on to servicing calls | AD-06 | SOI-04 |
| IF-08 | CMP-08 → CMP-03 | Assisted replacement | Reused | Not stated | Unchanged | AD-01 | — |
| TIF-01 | CMP-02 → CMP-06 | Read maintained address for review and confirmation | New [Conditional: SOI-05] — only if no existing Digital Banking path exists | Synchronous (proposed, AD-07) | Read only; personal data (section 11) | AD-07 | SOI-05 |
| TIF-02 | CMP-01 → CMP-07 | Additional customer verification before lost/stolen submission (and other scenarios if required) | New [Conditional: SOI-04] | Not proposed; mechanism for detailed design | Uses the existing verification capability; not applied unless formal assessment requires it | AD-06 | SOI-04 |

## 11. Data considerations and flows

- **Identity/session context:** from CMP-07 to CMP-01, available to CMP-02 [Fact: REF-13], and passed to CMP-03 so the platform can check card ownership (BR-02) [Proposed: AD-01].
- **Card information:** existing inquiry data, unchanged [Fact: REF-12].
- **Replacement request:** card, reason (scenario) and servicing context, from CMP-02 through CMP-03 to CMP-04. The servicing context's content is not established [Open: SOI-01].
- **Outcomes:** the digital-consumer outcome set from CMP-03 to CMP-02. CMP-02 reduces it to customer-safe classes: confirmation; cannot complete digitally; prompt assisted service for lost/stolen. Staff-oriented operational information and technical detail stay within CMP-02 for logging and support and are not sent to the channel [Proposed: AD-02] [Requirement: BR-03].
- **Delivery destination:** the maintained address, read from CMP-06 for display [Proposed: AD-07]. If the servicing context requires the consumer to supply the address, the address also moves to CMP-04 in the request [Conditional: SOI-01]. The design proposes no replacement-specific address [Fact: REF-12].
- **Storage:** Digital Banking stores no authoritative card status, eligibility or fulfillment status [Constraint: CON-01]. Audit records of customer-initiated replacement actions are expected [Constraint: SCON-01]. Where and what is recorded depends on SOI-04 and detailed design.
- **Sensitive data:** customer identity, card details and the maintained mailing address in a new digital journey. Privacy states this requires an applicability review (preliminary) [Fact: REF-13] [Open: SOI-04].

## 12. Identity and access considerations

- **Current facts:** authentication is by the established enterprise customer-authentication service. The authenticated context is available to CMP-02. An additional-verification capability exists and is not automatically applied. Its existence does not make it required [Fact: REF-13]. Assisted verification procedures "cannot simply be assumed equivalent to digital-channel authentication" [Fact: REF-13].
- **Proposals:**
  - Every replacement operation is invoked with the authenticated customer's identity context, so ownership is enforced by the platform's eligibility rules and not asserted by the channel [Proposed: AD-01, AD-03].
  - Access to replacement operations becomes an approved consumer relationship for CMP-02, granted only for the operations this journey needs; replacement request inquiry is included only under AD-04/C [Proposed: AD-01].
  - A scenario-aware additional-verification point exists before submission [Proposed: AD-06].
- **Open:** whether verification is required for each scenario, whether digital authentication satisfies servicing-control requirements, and what authorization and audit treatment applies [Open: SOI-04]. Who approves new consumer access to the replacement operations is not established [Open: SOI-07].

## 13. Non-functional requirements

No NFR target is established in the accepted requirements or the client material for this change, and none is invented [Open: SOI-06]. Architecture-relevant consequences of the design:

- **Availability and resilience:** submission depends synchronously on CMP-02, CMP-03 and CMP-04 [Conditional: SOI-01]. When any of them is unavailable, the journey gives the "cannot be completed digitally" outcome, and assisted servicing remains (CON-08). For lost/stolen, a timeout is handled as a technical failure under AD-04 and AD-05.
- **Duplicate submission:** a retry after an uncertain outcome is refused by the platform's "replacement already in progress" condition [Assumption: SASM-01].
- **Accessibility, performance and scalability:** no client targets are supplied. These are for detailed design under the bank's existing digital-banking standards, which are not in the repository (SOI-06).
- **Supportability:** see section 15.

## 14. Security, privacy and control considerations

No control conclusion is drawn here. Control functions determine their own conclusions ([REF-18](#22-supporting-references)).

- **Existing expectations to be met** [Constraint: SCON-01]: authenticated and appropriately authorized access to servicing operations, protection of customer information, assessment of sensitive actions for additional verification, and auditability of customer-initiated servicing actions. The design addresses each structurally: identity context on every operation, customer-safe outcome filtering, the AD-06 verification point, and audit at CMP-02.
- **Applicability questions for formal assessment** [Open: SOI-04], with the functions REF-13 names:
  - Identity & Access Engineering: digital authentication and verification capability.
  - Security Architecture (Digital Channel Security): channel security standards and the new consumer access to replacement operations.
  - Card Operations Controls (Card Servicing Control): servicing-control sufficiency per scenario, and whether lost and stolen differ (BR-01, RD-09).
  - Privacy: applicability review for the use of customer, card and address information.
  - Any control conditions before implementation (REF-13).
- **Design-identified considerations for the functions:** the new consumer class on the replacement operations (AD-01); the lost/stolen card being made unusable by a customer-initiated digital action; withholding staff-oriented outcome information from customers (AD-02); audit of digital replacement actions.
- No known control issue invalidates the design. The preliminary positions (damaged "may be sufficient"; lost and stolen "not approved as sufficient" on the session alone) are accommodated by AD-06.

## 15. Operational and support considerations

- **Logging and monitoring:** CMP-02 logs each replacement interaction with its servicing outcome, including detail withheld from the customer, correlated with the Card Servicing API interaction, so Digital Banking support can trace a customer's request [Proposed: AD-02]. Monitoring configuration is for later operational design.
- **Support ownership:** Digital Banking has no support procedure or dashboard for this journey today [Fact: REF-12]. A new support procedure is needed (later operational design) [Open: SOI-06]. Card Platform and Card Fulfillment keep their existing monitoring and support [Fact: REF-12].
- **Failure and recovery:**
  - Technical failures never produce a confirmation (AD-04).
  - Lost/stolen partial failures leave the card unusable without an accepted replacement [Fact: REF-13]. The design relies on servicing operational follow-up for those cases, and whether that follow-up is reached for a digital consumer is open [Open: SOI-02].
  - Detailed recovery and intermediate statuses are not designed here [Constraint: SCON-02].
- **Assisted servicing:** customers routed from the digital journey reach the existing assisted process. The exact channel is RD-15. Assisted staff see the platform's state through their existing tooling.

## 16. Dependencies

| Dependency | Type | Basis |
|---|---|---|
| Card Technology (Card Servicing API) delivers the digital-consumer contract and access for the replacement operations | Team and system | AD-01; REF-13 |
| Card Platforms confirms that the platform operations can serve a digital consumer unchanged, or delivers changes | Team and system | AD-01 [Conditional: SOI-01] |
| Digital Banking Services (Experience API) and Digital Banking Engineering (Channel) build the orchestration and journey | Teams | AD-02 |
| Customer Platforms provides read access to the maintained address if TIF-01 is needed | Team | AD-07 [Conditional: SOI-05] |
| Identity & Access Engineering provides additional verification if required | Team | AD-06 [Conditional: SOI-04] |
| Formal control assessment by the functions named in REF-13, coordinated by Daniel Mercer | Decision | SOI-04; [REF-11](#22-supporting-references) |
| Business decision on lost/stolen non-Accepted treatment, Maya Shah | Decision | SOI-03 |
| Approval of digital-consumer access to replacement operations (authority not established) | Decision | SOI-07 |
| RD-15 later UX/servicing refinement for exact assisted channel and wording | Later activity | [REF-09](#22-supporting-references) |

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

### 17.2 Assumptions

| Key | Assumption | Why currently necessary | Impact if false | Validating role or activity |
|---|---|---|---|---|
| SASM-01 | The platform's damaged-card and lost/stolen-card replacement operations each re-apply the replacement eligibility conditions at submission, including "another replacement is not already in progress", so a repeated digital submission after an uncertain outcome is refused rather than duplicated. Basis: the eligibility rules are platform-authoritative (REF-12 §2), and REF-13 §2 states the lost/stolen operation evaluates servicing conditions; neither states this for every operation | AD-03 and AD-04 rely on the platform, not the channel, to prevent duplicate replacements after a technical failure | A duplicate-protection mechanism would be needed in CMP-02 or the CMP-03 contract, and AD-04 would need revisiting | Victor Chen, designated representative for Card Platform matters ([REF-11](#22-supporting-references)) |

## 18. Alternatives considered

Trade-offs cite evidence where marked; the rest is technical reasoning.

### AD-01 — How a digital replacement request reaches replacement servicing

| Option | Description | Trade-offs |
|---|---|---|
| AD-01/A | Card Servicing API gains a digital-consumer contract, approved consumer access and servicing-context handling for the replacement operations; the Experience API consumes it; platform operations are reused | Matches the client's own description of what digital consumption "would require" (REF-13). Keeps one enterprise interface and the platform's authority (CON-01, CON-02) and follows the existing channel → Experience API → Card Servicing API pattern (CON-05). Reuses the lost/stolen guarantee. Cost: Card Technology change of unknown scope (CS-01); a new approval for consumer access (SOI-07). |
| AD-01/B | Reuse the existing operations and contract unchanged, by granting the Experience API access | **Ruled out by evidence:** the contract and access "are not sufficient … without further work", the servicing context differs, and some outcome information is meant for trained staff (REF-13). |
| AD-01/C | Route digital requests through the assisted-servicing application (CMP-08) | Keeps the only approved consumer. But it couples customer self-service to an unnamed application with no established owner (CSG-003). It would present a digitally authenticated request through a context built for staff-verified servicing, which REF-13 says cannot be assumed equivalent. And it does not avoid supplying servicing context. Not recommended. |
| AD-01/D | The Experience API integrates directly with the platform, bypassing the Card Servicing API | The operations are implemented behind the Card Servicing API (REF-13). This would create a second access path around the consumer restrictions (CON-09), depart from the established pattern (CON-05) and enlarge the Card Platforms change. Not recommended. |

### AD-02 — Where digital orchestration and outcome translation live

| Option | Description | Trade-offs |
|---|---|---|
| AD-02/A | In the Digital Banking Experience API | It is already the backend-for-channel that "invoke[s] supported servicing capabilities" (REF-12). No new component or ownership. Keeps staff-oriented information off the device. Adds responsibility to an existing service. |
| AD-02/B | A new dedicated digital card-replacement service (TCMP) between the Experience API and the Card Servicing API | Isolates the servicing-context translation and could serve other channels. But it adds a component, deployment and ownership with no evidenced need for reuse, and no owner is established. Not recommended now. |
| AD-02/C | In the Digital Banking Channel | Would move servicing outcome detail, including staff-oriented information, to the customer's device, which conflicts with BR-03 and REF-13. It risks channel-side rule logic (CON-02). Not recommended. |

### AD-03 — When eligibility is determined

| Option | Description | Trade-offs |
|---|---|---|
| AD-03/A | Call eligibility assessment after card and reason are chosen and before review; the replacement operation re-evaluates at submission | Routes ineligible customers before they review. May supply the damaged-card disclosure (SOI-02). The platform stays authoritative at submission (SASM-01). Two operations exposed. |
| AD-03/B | Submission only; eligibility is evaluated inside the replacement operation | Fewer operations exposed. But the customer learns of ineligibility only after reviewing and confirming, and the pre-submission damaged-card disclosure has no source. |
| AD-03/C | Channel pre-filters cards using inquiry data, then submits | Implies channel rule logic, contrary to CON-02. Not recommended as an eligibility mechanism. |

### AD-04 — How the submission outcome is determined and confirmed

| Option | Description | Trade-offs |
|---|---|---|
| AD-04/A | Synchronous submission; confirmation only on Accepted; every other outcome follows the BR-03 path | Directly satisfies AC1, AC13 and AC15. The lost/stolen guarantee makes the confirmation truthful (REF-13). Needs no Digital Banking state. Cost: an uncertain technical failure that was in fact accepted is shown as "not completed" (RSK-03). Depends on outcomes returning in-session (SOI-01). |
| AD-04/B | Asynchronous: record "received", confirm acceptance later | Required only if the operations do not return outcomes in-session. Introduces a customer-visible received/accepted distinction, a Digital Banking request store and a notification path, none of which are evidenced. Holds open the period in which a lost/stolen card's status is unknown to the customer. Conditional fallback only. |
| AD-04/C | AD-04/A plus a replacement request inquiry after a technical failure, to confirm if the request was in fact accepted | Better outcome for uncertain failures. Depends on whether inquiry can establish the final state, which is not established (CSG-004). Conditional extension. |

### AD-05 — Handling a lost/stolen request that is not accepted

| Option | Description | Trade-offs |
|---|---|---|
| AD-05/A | Make no statement that the card is usable; give guidance that enables prompt assisted service; rely on servicing operational follow-up for partial failures | Meets BR-03, AC14 and AC15 as written and never contradicts the platform's "not necessarily usable" semantics (REF-13). Needs no new interaction. Leaves the customer uncertain about the card, and relies on follow-up reaching digital-originated cases (SOI-02). |
| AD-05/B | AD-05/A plus a card-status read through the existing card inquiry after the failure, to tell the customer whether the card is usable | Gives the customer certainty and uses existing inquiry access (REF-13). Adds a business commitment the requirements do not make (CSG-005), and the reliability of status read immediately after a failure is not established. Only if Maya Shah requires status communication (SOI-03). |
| AD-05/C | AD-05/A plus a hand-off from the digital path into operational follow-up | Needed only if follow-up today depends on the assisted application directing it (SOI-02). Introduces a new interaction into servicing operations whose owner and interface are not established (CSG-003). Conditional. |

### AD-06 — Customer verification posture per scenario

| Option | Description | Trade-offs |
|---|---|---|
| AD-06/A | Existing session for all scenarios | Simplest. Contradicts no evidence for damaged, but for lost and stolen the session alone "has not been approved as sufficient" (REF-13); this risks redesign. |
| AD-06/B | Scenario-aware verification point before submission, using the existing verification capability; enabled per scenario as formal assessment determines | Accommodates all plausible control outcomes without changing structure. Keeps lost and stolen distinct (BR-01). Adds one conditional interaction (TIF-02). |
| AD-06/C | Additional verification for every scenario | Exceeds the preliminary damaged position and adds friction without an evidenced requirement. Could be configured within AD-06/B if assessment requires it. |

### AD-07 — Source and path for the delivery destination

| Option | Description | Trade-offs |
|---|---|---|
| AD-07/A | Experience API reads the maintained address from Customer Profile Service (TIF-01) | Uses the authoritative source (CON-03), the same one servicing uses. Adds an interface and moves personal data into the journey. |
| AD-07/B | Reuse an existing Digital Banking path to the maintained address, if one exists | No new interface, but its existence is not established (CSG-001). |
| AD-07/C | Destination returned by the card-servicing path (for example from eligibility assessment) | No evidence the operations return it. Not viable on current evidence. |

## 19. Architecture decisions

Every decision is *Proposed*. Aisha Rahman's position, as design owner with authority for "normal solution-design decisions within established architecture standards and the scope of the change" ([REF-18](#22-supporting-references)), is not recorded for any of them. No decision is recorded as approved.

| AD | Decision considered | Recommended direction | Rationale | Dependencies and assumptions | Unresolved conditions and conditional option | Status | Authority | ADR candidate |
|---|---|---|---|---|---|---|---|---|
| AD-01 | How a digital replacement request reaches replacement servicing | AD-01/A | Fits DRV-02, DRV-05 and DRV-09. Follows the client's own statement of the gap. The only option that keeps a single enterprise interface and the platform's guarantees | CS-01; CON-09; SOI-07 | SOI-01: if the servicing context cannot be supplied at API level, CMP-04 operations change on the same path (CMP-04 → Modified) | Proposed | Solution Architect within standards. Approval of consumer access to the replacement operations: authority not established (SOI-07). No enterprise-standard exception is identified; the standards are not supplied | **Yes.** Template criterion: "decisions with value beyond the immediate Solution Design, or decisions future teams need independently". It establishes digital-consumer access to enterprise replacement operations that Card Technology and later digital servicing changes would need independently of this design. Created only on user instruction. |
| AD-02 | Where orchestration and outcome translation live | AD-02/A | Existing backend-for-channel role; no new ownership; keeps staff-oriented information off the device (DRV-04) | CSG-004 | SOI-02 sets the outcome set to translate | Proposed | Solution Architect | No; local to this design |
| AD-03 | When eligibility is determined | AD-03/A | Early truthful routing (DRV-04); possible source for the damaged-card disclosure; platform stays authoritative (DRV-02) | SASM-01; CS-01 | SOI-01 (eligibility operation in contract scope); SOI-02 (damaged disclosure). If eligibility cannot be exposed, AD-03/B | Proposed | Solution Architect | No |
| AD-04 | How the submission outcome is determined and confirmed | AD-04/A, with AD-04/C if SOI-02 supports it | Satisfies AC1, AC13 and AC15 using the platform's guarantee; no Digital Banking state (DRV-02, DRV-03, DRV-04). Settles the C02 boundary as Accepted | SASM-01; CS-01; CSG-004 | SOI-01: if outcomes are not returned in-session, AD-04/B. SOI-02: inquiry fitness for AD-04/C | Proposed | Solution Architect; the customer-facing meaning stays as the requirements state it (Maya Shah) | No |
| AD-05 | Handling a lost/stolen request that is not accepted | AD-05/A | Meets the requirements as written without asserting a state the platform does not guarantee (DRV-03, DRV-04) | CS-02; CSG-005 | SOI-03: if Maya Shah requires status communication, AD-05/B. SOI-02: if follow-up depends on the assisted application, AD-05/C | Proposed | Solution Architect for design. Business treatment: Maya Shah (SOI-03) | No |
| AD-06 | Verification posture per scenario | AD-06/B | Accommodates the preliminary control positions without presuming the conclusion (DRV-06); keeps lost and stolen distinct (BR-01) | CS-05; CSG-002 | SOI-04 determines enablement per scenario and any authorization or audit treatment | Proposed | Solution Architect for structure. Control conclusions: the control functions (REF-18) | No |
| AD-07 | Source and path for the delivery destination | Source CMP-06 always; AD-07/B if an existing path exists, else AD-07/A | Authoritative source (DRV-07); avoids a new interface where one exists | CSG-001 | SOI-05 (path). SOI-01: if the address forms part of the servicing context, it also moves in the request | Proposed | Solution Architect | No |

## 20. Risks, issues and open questions

| RSK | Risk or issue | Impact | Ownership (where established) | Expected resolution activity |
|---|---|---|---|---|
| RSK-01 | The Card Servicing API adaptation proves larger than expected, or requires platform change (CS-01) | Delivery scope, sequencing and Card Platforms dependency grow | Not established. Owen Clarke and Victor Chen are designated representatives, not owners of the risk | SOI-01; detailed interface design |
| RSK-02 | The authority that approves digital-consumer access to replacement operations is not established | Delay to AD-01 | Not established | SOI-07; Digital Architecture Review |
| RSK-03 | A technical failure that was in fact accepted is shown to the customer as "not completed digitally" | Customer contacts assisted servicing unnecessarily; for lost/stolen the card is already unusable, which is consistent with AC15 | — | AD-04/C if SOI-02 supports it; RD-15 guidance wording |
| RSK-04 | A lost/stolen partial failure from the digital journey leaves an unusable card with no accepted replacement and no operational follow-up | Customer without a working card | Not established | SOI-02, SOI-03 |
| RSK-05 | Formal control assessment requires verification, authorization or audit treatment beyond what AD-06 accommodates | Identity integration change; possible control conditions before implementation | Control functions, for their conclusions | SOI-04 |
| RSK-06 | The maintained address shown at review differs from the one used at fulfillment if it changes in between | Customer sees an outdated destination | — | Detailed design; CS-06 under RD-15 |
| RSK-07 | No NFR targets or Digital Banking support procedure exist for the journey | Operability gaps at go-live | Not established | SOI-06; later operational design |

**Open questions** (detail in [solution-open-items.md](solution-open-items.md)):
- SOI-01: servicing context, contract scope and in-session outcomes (CS-01).
- SOI-02: digital-consumer outcome information, inquiry fitness and partial-failure follow-up (CSG-004, CS-02).
- SOI-03: business treatment of lost/stolen non-Accepted (CSG-005).
- SOI-04: formal control applicability (CS-05).
- SOI-05: existing path to the maintained address (CSG-001).
- SOI-06: NFR targets and support standards.
- SOI-07: authority for consumer-access approval.

Current-state gap dispositions are in section 6.1.

## 21. Delivery considerations

- **Sequencing:** the Card Servicing API digital-consumer contract (and any platform change) precedes Experience API and channel work. The SOI-01 answer sets the size of this dependency.
- **Control assessment:** SOI-04 is likely to gate implementation for lost/stolen at least. REF-13 lists "whether any specific control conditions must be satisfied before implementation" as open.
- **Coexistence:** assisted replacement (IF-08) continues unchanged alongside the digital path. Both reach the same platform operations, so the platform's "replacement already in progress" rule governs concurrent requests across channels [Assumption: SASM-01].
- **Rollout:** no migration is involved. Releasing scenarios in stages (for example damaged before lost/stolen while control assessment completes) is not proposed. It would change the delivered business scope and would be Maya Shah's decision.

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
| REF-09 | [business-acceptance.md](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md) | Maya Shah, accountable business/product owner (relayed) | Client change evidence | Acceptance of the package; C01 to C03 positions; deferred items; not architecture approval | SRC-06 |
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
| REF-21 | [feature.md](../requirements/feature.md) | Delivery output accepted by Maya Shah (REF-09) | Accepted requirements | Business intent only | SRC-13 |
| REF-22 | [user-stories.md](../requirements/user-stories.md) | Delivery output accepted by Maya Shah (REF-09) | Accepted requirements | Business intent only | SRC-14 |
| REF-23 | [requirements-readiness-assessment.md](../requirements/requirements-readiness-assessment.md) | Requirements-elaboration workflow | Other delivery context | Working self-check | SRC-22 |
| REF-24 | [independent-review-001.md](../requirements-reviews/independent-review-001.md) | Requirements-reviewer workflow | Requirements review context | Advisory; "No blocking findings" | SRC-23 |
| REF-25 | [review-findings-tracker.md](../requirements/review-findings-tracker.md) | Requirements-elaboration workflow | Requirements review context | Finding dispositions; C01, C02 and L01 to L04 deferred | SRC-24 |
| REF-26 | [current-state-assessment.md](../current-state/current-state-assessment.md) | Current-state-impact workflow | Current-state working artifact | Working; CON, CSG, RIM keys | — |
| REF-27 | [current-state-components.md](../current-state/current-state-components.md) | Current-state-impact workflow | Current-state working artifact | CMP keys | — |
| REF-28 | [current-state-interfaces.md](../current-state/current-state-interfaces.md) | Current-state-impact workflow | Current-state working artifact | IF keys | — |
| REF-29 | [current-state-context-diagram.md](../current-state/current-state-context-diagram.md) | Current-state-impact workflow | Current-state working artifact | Current context | — |
| REF-30 | [current-state-flow-diagram.md](../current-state/current-state-flow-diagram.md) | Current-state-impact workflow | Current-state working artifact | Current flows | — |
| REF-31 | [current-state-readiness.md](../current-state/current-state-readiness.md) | Current-state-impact workflow | Current-state working artifact | Gap triage; "Ready with material evidence gaps" | — |

Diagrams: [target-context-diagram.md](target-context-diagram.md), [target-interaction-diagram.md](target-interaction-diagram.md). Separate decision records: none created; AD-01 is a candidate.

**Not applied:** the intake and requirements-stage templates, standards and guidance (they govern earlier activities), and `enterprise-inputs/changes/CR-2026-0193/` (a different change).

## 23. Review and approval

| Field | Value |
|---|---|
| Review route | Digital Architecture Review ([REF-18](#22-supporting-references); [REF-11](#22-supporting-references)) |
| Reviewer / review group | Not yet established. Daniel Mercer and Aisha Rahman coordinate participation; a named reviewer is not required before scheduling ([REF-11](#22-supporting-references)) |
| Review outcome | Not reviewed |
| Conditions | None recorded |
| Architecture approval | None recorded. The document owner cannot self-approve ([REF-18](#22-supporting-references)) |
| Control assessments | None recorded |

## History

- 2026-12-03: Created (New pass, workflow draft 0.1). The template's 23 sections are followed in order. Sources REF-01 to REF-31 registered. DRV-01 to DRV-09; SCON-01 to SCON-03; SASM-01; AD-01 to AD-07 (all Proposed; AD-01 an ADR candidate); no TCMP; TIF-01 and TIF-02 (both conditional); TR-01 to TR-10; RSK-01 to RSK-07. Current-state gaps dispositioned (section 6.1); CS-02 differs from the current-state triage (XA-01). Working readiness: Not ready for architecture review. Clarifications SOI-01 to SOI-04 raised.
  - Placement note: current-state gap dispositions are in section 6.1, because the template has no dedicated home and section 6 covers current-state context.
