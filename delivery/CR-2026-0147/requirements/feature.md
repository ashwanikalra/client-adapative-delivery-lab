# Feature: Request replacement of an existing debit card through digital banking

**Maturity:** Accepted for solution assessment. Business acceptance by Maya Shah, accountable business/product owner, covers the current content. She accepted the package on 2026-12-01 (RD-21). After the SOI-03 refinement to story F01-S01 (RD-22), she confirmed that all three conditions of her conditional acceptance are satisfied, that the refinement is accepted and that the package retains business acceptance ([business-acceptance.md — Final confirmation of the SOI-03 requirements refinement](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md#final-confirmation-of-the-soi-03-requirements-refinement); RD-23, RD-24). In the [working readiness assessment](requirements-readiness-assessment.md), every applicable readiness expectation is Supported. Open items RD-08, RD-09, RD-15 and RD-20 remain open for later activities; the acceptance does not resolve them, and it is not architecture, control, UX or solution-design approval. This is a working self-check, not an independent review. *Superseded 2026-12-03 (cause: RD-24 answered):* the previous maturity statement, "Ready for business review. …", is quoted in full in History (2026-12-03, RD-24 pass).
**Feature key:** F01 (workflow key, not a client identifier) · **Client identifier:** Not yet assigned
**Originating change request:** CR-2026-0147 ([intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md))
**Template:** [feature-template.md](../../../enterprise-inputs/templates/feature-template.md)
**Last updated:** 2026-12-03

> The maturity states below are owned by the requirements-elaboration workflow. They are not client-defined policy or terminology.

## Feature ID

Not yet assigned. The template says the work-management system assigns it. The workflow key F01 is used until then.

## Feature title

Request replacement of an existing debit card through digital banking [Client evidence: [intake-record.md — Title](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]

## Business context / problem

Customers who need to replace an existing debit card have limited self-service options today, and may need to contact the bank or visit a branch. Everyday Banking wants to offer a digital self-service option for eligible replacement requests. [Client evidence: [intake-record.md — Business problem / opportunity, Owning business area](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]

Debit-card replacement is a routine servicing need for which some customers currently require assisted service. Digital self-service for eligible replacement scenarios is intended to improve customer convenience and to reduce avoidable assisted-servicing demand, while assisted service is kept for situations that cannot appropriately be completed digitally. [Client evidence: [intake-record.md — Business rationale](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); Client decision: RD-05, accountable business/product owner]

## Feature objective

Allow more customers to complete an eligible debit-card replacement request through digital banking without requiring assisted servicing. [Client evidence: [intake-record.md — Expected outcome](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]

No success indicator or measurable target has been recorded, and none is assumed.

## Scope

- A debit-card replacement capability within the existing authenticated digital-banking experience. It covers replacement requests for existing debit cards, and confirmation to the customer that the request has been submitted. [Client evidence: [intake-record.md — High-level scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]
- The supported replacement scenarios are a damaged card the customer still has, a lost card, and a stolen card (BR-01). [Client decision: RD-01, accountable business/product owner]
- Reporting a lost or stolen card through this capability means requesting its replacement. [Client decision: RD-10, accountable business/product owner]
- The capability must operate within the bank's existing debit-card products and servicing model. Human-assisted servicing must remain available for replacement situations that cannot be completed digitally. [Constraint: [intake-record.md — Known assumptions / constraints](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); [discovery-responses-round-1.md — RD-06](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md#rd-06-known-constraints)]

## Out of scope

- New-card applications. [Client evidence: [intake-record.md — Out of scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]
- Replacement of credit cards. [Client evidence: [intake-record.md — Out of scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]
- Routine card expiry/renewal, and expired or expiring cards, which stay with the existing renewal process. [Client decision: RD-01, RD-04, RD-10, accountable business/product owner; [intake-record.md — Out of scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]
- Business-banking debit cards. [Client decision: RD-04, accountable business/product owner; [intake-record.md — Out of scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]
- Temporary card suspension. [Client decision: RD-10, accountable business/product owner; [intake-record.md — Out of scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]
- Card-location / "find my card" functionality. [Client decision: RD-10, accountable business/product owner; [intake-record.md — Out of scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]
- Status-only lost/stolen reporting, where the customer is not requesting card replacement. [Client decision: RD-10, accountable business/product owner; [intake-record.md — Out of scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]
- Changing the customer's address as part of the debit-card replacement journey. This feature does not define the separate process for correcting delivery information. [Client decision: RD-17, accountable business/product owner; [discovery-responses-round-3.md — RD-17, Authority confirmations](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#authority-confirmations); [intake-record.md — Out of scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]
- Introducing a new debit-card product or redefining the underlying product. [Constraint: [intake-record.md — Known assumptions / constraints](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]

The Client Delivery Lead records these as scope refinements, not a material scope change from intake. [Client evidence: [discovery-responses-round-3.md — RD-16](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#rd-16-authorized-intake-updates)]

## Customer/user groups

Existing personal-banking customers using authenticated digital banking. [Client evidence: [intake-record.md — Affected customer/channel](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)] Business-banking debit cards are excluded. [Client decision: RD-04, accountable business/product owner]

Which customers and cards can use the capability is governed by BR-02.

## High-level functional requirements

- **FB-01:** A customer can request replacement of their existing debit card through authenticated digital banking when the card is damaged and still in their possession, lost, or stolen, and the request meets the eligibility conditions (BR-01, BR-02). [Client evidence: [intake-record.md — High-level scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); Client decision: RD-01, RD-02, RD-11, accountable business/product owner]
- **FB-02:** Successful submission of a replacement request results in a confirmation to the customer, presenting the information in BR-05. [Client evidence: [intake-record.md — High-level scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); Client decision: RD-10, RD-17, accountable business/product owner]
- **FB-03:** When a replacement request cannot be completed digitally, the customer is told so and receives appropriate next-step guidance to assisted servicing (BR-03). [Client decision: RD-03, RD-06, RD-10, RD-11, RD-13, accountable business/product owner]
- **FB-04:** The customer identifies the debit card requiring replacement and the applicable replacement reason, then reviews and confirms the replacement request before submitting it, understanding the information in BR-05, including what will happen to the existing card (BR-04). [Client decision: RD-10, RD-17, accountable business/product owner]
- **FB-05:** What happens to the existing card after a successful submission depends on the replacement reason (BR-04). [Client decision: RD-10, accountable business/product owner; Client evidence: [discovery-responses-round-2.md — RD-11](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-11-eligibility), debit-card servicing SME]

## Business rules

- **BR-01 Supported scenarios:** A replacement request can concern only one of these scenarios: a damaged card the customer still has; a lost card; a stolen card. Routine card expiry/renewal is not a supported scenario and stays with the existing renewal process. Lost and stolen are distinct replacement reasons. They are not assumed to have identical servicing or control requirements, even though the customer-visible card treatment is similar (BR-04). [Client decision: RD-01, RD-10, accountable business/product owner] Control implications are not yet assessed [Unresolved: RD-09].
- **BR-02 Eligibility:** A replacement request can be completed through digital banking only when all of the following are true. [Client decision: RD-02, RD-11, accountable business/product owner; Client evidence: [discovery-responses-round-2.md — RD-11](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-11-eligibility), existing servicing rules confirmed by the debit-card servicing SME]
  - The customer is an existing personal-banking customer using authenticated digital banking.
  - The card is an active personal-banking debit card that belongs to the authenticated customer.
  - The card is associated with an open personal-banking relationship.
  - The card has not already been permanently closed or replaced.
  - No replacement request is already in progress for that card.
  - The card is not subject to a servicing restriction requiring staff intervention, and no servicing condition requires assisted handling.
  - The request concerns a supported scenario (BR-01).

  "Active card" by itself is not sufficient eligibility. The internal servicing conditions that require assisted handling are not listed individually as customer-facing requirements. [Client evidence: [discovery-responses-round-2.md — RD-11](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-11-eligibility)]
- **BR-03 Request cannot be completed digitally:** [Client decision: RD-03, RD-06, RD-10, RD-11, RD-13, accountable business/product owner]
  - The customer is told that the request could not be completed digitally.
  - The customer receives appropriate next-step guidance, directing them to an appropriate assisted-servicing channel. Human-assisted servicing must remain available in this case.
  - Where a lost or stolen replacement cannot be successfully processed digitally, the guidance must enable the customer to obtain prompt assisted service.
  - Customer-facing messaging does not expose internal processing or technical failure details.
  - The customer is not told that a replacement request was submitted unless submission actually succeeded.
  - A request that does not meet BR-02 is routed appropriately, never in a way that bypasses the servicing restriction.
  - Servicing, UX or control participants may influence how these outcomes are satisfied, but may not silently change them; any change to these business requirements returns to the accountable business/product owner. [Client evidence: [discovery-responses-round-3.md — RD-13](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#rd-13-fallback-behaviour-authority)]
  - The exact assisted channel, wording and presentation for each situation stay open for a later activity [Unresolved: RD-15].
- **BR-04 Existing-card treatment:** [Client decision: RD-10, RD-17, accountable business/product owner; Client evidence: [discovery-responses-round-2.md — RD-11](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-11-eligibility), debit-card servicing SME]
  - Before confirming the request, the customer can understand whether the existing card will remain usable or become unusable as a result (BR-05).
  - **Damaged:** the existing card may remain usable while the replacement is being processed, unless another servicing condition requires it to be disabled.
  - **Lost or stolen:** successful acceptance of the replacement request means the existing card must no longer be usable. A lost/stolen replacement must not be represented to the customer as successfully accepted while the existing card is represented as continuing to be usable. [Client decision: lost/stolen-card business invariant, accountable business/product owner, based on the SME's existing servicing rules ([discovery-responses-round-3.md — Authority confirmations](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#authority-confirmations))]
  - For requirements purposes, "successfully submitted" (RD-10) and "accepted replacement request" (RD-11) describe the same business boundary. The internal sequence of submission, acceptance and card-status processing is not decomposed in these requirements. [Client evidence: [discovery-responses-round-3.md — Lost/stolen business-event interpretation](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#loststolen-business-event-interpretation), as returned by the Client Delivery Lead]
- **BR-05 Review before submission and confirmation content:** [Client decision: RD-17, accountable business/product owner; [discovery-responses-round-3.md — RD-17, Authority confirmations](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#authority-confirmations)]
  - The customer reviews and confirms the replacement request before submitting it. Before confirming, the customer can understand:
    - which debit card is being replaced;
    - the selected replacement reason;
    - whether the existing card will remain usable or become unusable as a result of the request (BR-04);
    - the delivery destination currently associated with the replacement, sufficiently to recognize where the replacement card is expected to be delivered.
  - After successful submission, the customer is informed:
    - that the replacement request was successfully submitted;
    - which card/request the confirmation relates to;
    - the replacement reason;
    - the relevant status of the existing card (BR-04);
    - the expected delivery destination;
    - any required business-level next step while awaiting replacement. No specific business-level next step is established, and none needs to be established before requirements review. [Client decision: RD-18, accountable business/product owner; [discovery-responses-round-4.md — RD-18](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md#rd-18-business-level-next-steps-in-the-confirmation)] Whether later servicing or UX work identifies any is open [Unresolved: RD-20].
  - These requirements do not establish screen layout, exact wording, technical status information or an unconfirmed delivery timeframe. [Client evidence: [discovery-responses-round-3.md — RD-17: Successful-submission confirmation](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#rd-17-successful-submission-confirmation)]

## Dependencies

- Existing debit-card servicing capability. [Client evidence: [intake-record.md — Known dependencies](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]
- Additional impacted capabilities, systems and dependencies have not yet been assessed [Unresolved: RD-08]. These may stay open into solution assessment. [Client evidence: [client-clarifications.md — Handling of open items](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md)]

## Assumptions / open questions

No assumptions have been established. The established constraints are recorded under Scope and Out of scope. The client instructed that no speculative regulatory, security, fraud or technical constraints be added, and that no additional assumptions be invented. [Client evidence: [discovery-responses-round-1.md — RD-06](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md#rd-06-known-constraints); [discovery-responses-round-2.md — RD-14](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-14-intake-constraints)]

| Item | Open question | Blocking |
|---|---|---|
| RD-20 | Business-level next steps for the confirmation, if later servicing or UX work identifies any | Non-blocking (later servicing or UX work) |
| RD-15 | Exact assisted channel, wording and presentation | Non-blocking (later UX elaboration / appropriate later activity) |
| RD-08 | Additional impacted capabilities, systems and dependencies | Non-blocking (solution assessment) |
| RD-09 | Control implications, including any lost/stolen differences | Non-blocking (control assessment) |

Daniel Mercer, Delivery Lead, coordinates subsequent delivery participation for these items. Architecture and control representatives will be confirmed when those assessments begin. Sofia Bennett contributes to outstanding servicing questions within her authority. Maya Shah retains authority over business requirements and scope decisions. [Client evidence: [discovery-responses-round-4.md — RD-19](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md#rd-19-ownership-of-items-carried-into-later-activities)]

Business acceptance by Maya Shah is recorded (RD-21). She confirms that the remaining deferred/open items above may progress into their appropriate later delivery activities, and that the acceptance does not imply they are resolved. [Client decision: [business-acceptance.md](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md), accountable business/product owner] *Superseded 2026-12-01 (cause: RD-21):* "Business acceptance by Maya Shah is not yet recorded [Unresolved: RD-21]."

Maya Shah has given conditional acceptance of the SOI-03 refinement to F01-S01 (RD-22). [Client evidence: [business-acceptance.md — Conditional acceptance of the SOI-03 requirements refinement](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md#conditional-acceptance-of-the-soi-03-requirements-refinement)] Elena Park's verification is recorded and shows conditions 1 and 3 satisfied (RD-23). [Client evidence: [soi-03-refinement-verification.md](../../../enterprise-inputs/changes/CR-2026-0147/soi-03-refinement-verification.md)] Maya Shah has since confirmed that all three conditions are satisfied, that the SOI-03 refinement is accepted and that the package retains business acceptance (RD-24). [Client decision: RD-24, accountable business/product owner ([business-acceptance.md — Final confirmation of the SOI-03 requirements refinement](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md#final-confirmation-of-the-soi-03-requirements-refinement))] *Superseded 2026-12-03 (cause: RD-24 answered):* "Condition 2, "No other business behaviour, scope or previously accepted requirement changes", is not covered by that verification and is not yet shown [Unresolved: RD-24]." *Superseded 2026-12-03 (cause: RD-23 answered):* "Its conditions are not yet shown satisfied: Elena Park's verification is not recorded [Unresolved: RD-23]."

Details are in the [discovery log](requirements-discovery-log.md).

## Linked change request

CR-2026-0147 ([intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)). Traceability runs CR-2026-0147 → F01 → stories → acceptance criteria. [Client evidence: [client-clarifications.md — Requirements elaboration](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md)]

## Feature acceptance conditions

- **FAC-1:** A customer who meets the eligibility conditions (BR-02) can identify the card and the replacement reason, review and confirm the request with the information in BR-05, and complete a replacement request for a supported scenario (BR-01) through authenticated digital banking without assisted servicing, receiving a confirmation with the BR-05 content on successful submission. [Client evidence: [intake-record.md — Expected outcome, High-level scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); Client decision: RD-01, RD-02, RD-10, RD-11, RD-17, accountable business/product owner] No specific business-level next step is established for the confirmation [Client decision: RD-18, accountable business/product owner]. Any that later servicing or UX work identifies are open [Unresolved: RD-20].
- **FAC-2:** A customer whose replacement request cannot be completed digitally is told so and receives appropriate next-step guidance to assisted servicing, without internal processing or technical failure details being exposed, without being told a request was submitted unless it was, and without bypassing any servicing restriction (BR-03). [Client decision: RD-03, RD-06, RD-11, RD-13, accountable business/product owner]
- **FAC-3:** After a successful submission, the existing card is treated according to the replacement reason, and a lost/stolen replacement is never represented as accepted while the existing card is represented as still usable (BR-04). [Client decision: RD-10, lost/stolen-card business invariant, accountable business/product owner]

## Stories

| Story ID | Title | Maturity | Traces to (FB / BR) |
|---|---|---|---|
| F01-S01 | Request replacement of an existing debit card | Accepted for solution assessment. *Superseded 2026-12-03 (cause: RD-24 answered):* "Ready for business review (Accepted for solution assessment until 2026-12-03; see History)" | FB-01 to FB-05; BR-01 to BR-05 |

See [user-stories.md](user-stories.md).

## Sources

- [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)
- [client-clarifications.md](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md)
- [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md)
- [owner-confirmation.md](../../../enterprise-inputs/changes/CR-2026-0147/owner-confirmation.md)
- [discovery-responses-round-1.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md)
- [discovery-responses-round-2.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md)
- [discovery-responses-round-3.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md)
- [discovery-responses-round-4.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md)
- [business-acceptance.md](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md)
- [solution-design-clarification.md](../../../enterprise-inputs/changes/CR-2026-0147/solution-design-clarification.md) (SOI-03 only)
- [soi-03-refinement-verification.md](../../../enterprise-inputs/changes/CR-2026-0147/soi-03-refinement-verification.md)
- [feature-template.md](../../../enterprise-inputs/templates/feature-template.md)
- [requirements-discovery-log.md](requirements-discovery-log.md)

## History

- 2026-11-30: Created at **Discovery draft**. Basis: only intake and pre-existing client evidence. No discovery answers are recorded.
- 2026-11-30: Moved from **Discovery draft** to **In elaboration**. Basis: round-1 answers to RD-01, RD-02, RD-03, RD-04 and RD-06 were decided by Maya Shah, accountable business/product owner. They are recorded in [discovery-responses-round-1.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md).
- 2026-11-30: Superseded content, replaced from the round-1 answers:
  - *Superseded (cause: RD-01).* Scope: "Which replacement scenarios are supported is not yet established [Unresolved: RD-01]."
  - *Superseded (cause: RD-04).* Out of scope: "Whether there are any further exclusions has not yet been determined [Unresolved: RD-04]."
  - *Superseded (cause: RD-02).* Customer/user groups: "Which of these customers are eligible to make a request is not yet established [Unresolved: RD-02]."
  - *Superseded (cause: RD-01, RD-02, RD-03).* FB-01: "A customer can request replacement of an existing debit card through authenticated digital banking. … Still unknown: the replacement scenarios supported [Unresolved: RD-01], eligibility [Unresolved: RD-02], and what happens when a request cannot be completed digitally [Unresolved: RD-03]."
  - *Superseded (cause: RD-01, RD-02).* High-level functional requirements: "The detailed customer journey and servicing behaviour have not yet been defined. … They will be explored once RD-01 and RD-02 are answered."
  - *Superseded (cause: RD-01, RD-02).* Business rules: "No business rules have been established yet. Eligibility rules are not yet defined [Unresolved: RD-02]. Rules for each supported scenario depend on RD-01 [Unresolved: RD-01]."
  - *Superseded (cause: RD-06).* Assumptions / open questions: "No assumptions have been established. The intake records assumptions and constraints as 'To be validated during requirements elaboration'."
  - *Superseded (cause: RD-01, RD-02).* FAC-1: "An eligible customer can complete a debit-card replacement request through authenticated digital banking without assisted servicing, and receives confirmation that the request has been submitted. … What 'eligible' means and which scenarios are covered are not yet established [Unresolved: RD-01, RD-02]."
  - Added: FB-03, BR-01, BR-02, BR-03, FAC-2.
- 2026-11-30: Round-2 answers incorporated ([discovery-responses-round-2.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md)): RD-10 and the RD-11 decision by Maya Shah; the RD-11 existing servicing rules confirmed by Sofia Bennett, debit-card servicing SME; RD-05 and RD-14 applied to the intake record. Maturity stays **In elaboration**: RD-13 (deciding role not recorded) and RD-17 are Potentially blocking. Superseded content:
  - *Superseded (cause: RD-05).* Business context: "The business rationale is not recorded in the intake record [Unresolved: RD-05]."
  - *Superseded (cause: RD-14).* Scope constraint source: "[Constraint: discovery-responses-round-1.md — RD-06]" alone. The constraint is now also in the intake record. The second sentence of the constraint was added from the same source.
  - *Superseded (cause: RD-11).* Customer/user groups: "Eligibility conditions are set out in BR-02. The detailed card-status conditions are not yet established [Unresolved: RD-11]."
  - *Superseded (cause: RD-10).* FB-01: "… The scenarios are not assumed to behave identically. What each scenario requires and how they differ is not yet established [Unresolved: RD-10]."
  - *Superseded (cause: RD-10).* FB-02: "The customer is given confirmation that the replacement request has been submitted. … What the confirmation must present is not yet established; it is expected to follow from RD-10 [Unresolved: RD-10]." Confirmation content is now tracked by RD-17.
  - *Superseded (cause: RD-11).* BR-02 third condition: "The debit card is an active card eligible for replacement. The detailed card-status or servicing rules that define 'eligible for replacement' are not yet established [Unresolved: RD-11]."
  - *Superseded (cause: RD-13 response, RD-15).* BR-03 last bullet: "The message and the assisted channel for each reason are not yet established, and may depend on why the request cannot proceed [Unresolved: RD-13]."
  - *Superseded (cause: RD-10, RD-11).* FAC-1: "A customer who meets the eligibility conditions (BR-02) can complete a debit-card replacement request for a supported scenario (BR-01) … Scenario-specific outcomes and detailed eligibility are not yet established [Unresolved: RD-10, RD-11]."
  - *Superseded (cause: round-2 answers).* Open-question table rows for RD-10, RD-11, RD-12, RD-14 and RD-05, now answered.
  - Added: Scope (lost/stolen reporting means replacement); Out of scope (expired/expiring cards, temporary suspension, "find my card", status-only notification); FB-04, FB-05; BR-04; FAC-3; BR-01 lost/stolen distinction; BR-03 routing bullet; open items RD-15, RD-16, RD-17.
- 2026-11-30: Round-3 answers incorporated ([discovery-responses-round-3.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md)): RD-13 and RD-17 decided by Maya Shah, accountable business/product owner; the lost/stolen-card business invariant and the address-change boundary approved by Maya Shah; RD-16 intake updates authorized by the Client Delivery Lead and applied. Maturity stays **In elaboration**: RD-18 (required business-level next steps in the confirmation) and RD-19 (ownership of items carried into later activities) are Potentially blocking. Superseded content:
  - *Superseded (cause: RD-16).* Out of scope, closing line: "Whether the RD-10 boundaries should also be recorded in the intake record is an open upstream correction [Unresolved: RD-16]." The boundaries are now in the intake record. The "find my card" and status-only lines were reworded to the intake wording; their meaning is unchanged.
  - *Superseded (cause: RD-17).* FB-02: "Successful submission of a replacement request results in confirmation to the customer. … Whether the confirmation must present anything beyond the fact that the request was submitted is not yet established [Unresolved: RD-17]."
  - *Superseded (cause: RD-13).* FB-03: "When a replacement request cannot be completed digitally, the customer is told so and directed to assisted servicing (BR-03)."
  - *Superseded (cause: RD-17).* FB-04: "… and is told before final submission what will happen to the existing card (BR-04). … Whether the customer must provide or confirm anything else is not yet established [Unresolved: RD-17]."
  - *Superseded (cause: RD-13).* BR-03 bullets: "The customer is directed to an appropriate assisted-servicing channel." "Internal processing or technical failure information is not exposed to the customer." "Further behaviour for particular situations was returned in the round-2 responses without a recorded deciding role. It is not yet established [Unresolved: RD-13]."
  - *Superseded (cause: RD-17, lost/stolen invariant).* BR-04 bullets: "Before final submission, the customer is told what will happen to the existing card." "**Lost or stolen:** the existing card must no longer be usable once the replacement request is successfully submitted."
  - *Superseded (cause: RD-13, RD-17).* FAC-1 to FAC-3 earlier wording, and the open-question rows for RD-13, RD-16 and RD-17, now answered.
  - Added: Out of scope (address change); BR-05; open items RD-18 and RD-19.
- 2026-12-01: Round-4 answers incorporated ([discovery-responses-round-4.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md)). RD-18 was decided by Maya Shah, accountable business/product owner. RD-19 was provided by the Client Delivery Lead, with the round-4 readiness position ([client-clarifications.md — Round 4 readiness position](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#round-4-readiness-position)).
  - Moved from **In elaboration** to **Ready for business review**. Basis: the working readiness assessment shows every applicable expectation Supported except business acceptance. "Stories contain acceptance criteria" became Supported through RD-18, and "Ownership should be known" became Supported through RD-19. No Blocking or Potentially blocking item stands in the way of this state, and the working checks find no unresolved defect. The Client Delivery Lead's overall position is that the change "has sufficient established business requirements to proceed to independent requirements review", which "does not constitute final business acceptance". That position is consistent with this state; it is not the basis for it.
  - *Superseded (cause: RD-18).* BR-05 confirmation bullet: "any required business-level next step while awaiting replacement. Which next steps, if any, are required is not yet established [Unresolved: RD-18]."
  - *Superseded (cause: RD-18).* FAC-1 closing sentence: "Required business-level next steps in the confirmation are not yet established [Unresolved: RD-18]."
  - *Superseded (cause: RD-18, RD-19).* Open-question rows: "RD-18 | Which business-level next steps, if any, the confirmation must tell the customer while awaiting replacement | Potentially blocking"; "RD-19 | Ownership of RD-08 and of the RD-15 channel input | Potentially blocking".
  - Added: open item RD-20 (Non-blocking); participation note for open items; business acceptance item RD-21.

- 2026-12-01: Business acceptance incorporated ([business-acceptance.md](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md): RD-21, decided by Maya Shah, accountable business/product owner).
  - Moved from **Ready for business review** to **Accepted for solution assessment**. Basis: the readiness conditions for Ready for business review continue to hold in the working readiness assessment, and business acceptance by the role the Requirements Readiness Standard requires is now recorded in the change folder. The acceptance covers the current content, which is unchanged since commit `822b801`. No business requirement, rule or acceptance criterion changed.
  - *Superseded (cause: RD-21).* Maturity: "Ready for business review. … Business acceptance by Maya Shah is not yet recorded (RD-21). …"; Stories table maturity for F01-S01: "Ready for business review"; open-question line "Business acceptance by Maya Shah is not yet recorded [Unresolved: RD-21]."
- 2026-12-03: SOI-03 targeted refinement applied to story F01-S01 only: acceptance criteria F01-S01-AC16 and AC17 were added (RD-22). Maya Shah's authorization covers "the applicable User Story and Acceptance Criteria" ([solution-design-clarification.md — SOI-03](../../../enterprise-inputs/changes/CR-2026-0147/solution-design-clarification.md#authorization-for-a-targeted-requirements-refinement)). No feature-level content changed: scope, out of scope, FB-01 to FB-05, BR-01 to BR-05 and FAC-1 to FAC-3 are all unchanged.
  - Moved from **Accepted for solution assessment** to **Ready for business review**. Basis: the feature's maturity cannot exceed F01-S01's, and F01-S01 moved for the same reason. Maya Shah's conditional acceptance ([business-acceptance.md](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md#conditional-acceptance-of-the-soi-03-requirements-refinement)) keeps Accepted for solution assessment only once its conditions are satisfied, including Elena Park's verification, which is not recorded (RD-23).
  - *Superseded (cause: RD-22, RD-23).* Maturity: "Accepted for solution assessment. …"; Stories table maturity for F01-S01: "Accepted for solution assessment".
- 2026-12-03 (later pass): Elena Park's verification of the SOI-03 refinement incorporated ([soi-03-refinement-verification.md](../../../enterprise-inputs/changes/CR-2026-0147/soi-03-refinement-verification.md); RD-23 answered for conditions 1 and 3).
  - Maturity stays **Ready for business review**, because F01-S01 stays there. Condition 2 of Maya Shah's conditional acceptance is not covered by the verification and is not yet shown (RD-24, raised to Maya Shah).
  - No feature content changed. Only the maturity note, the open-questions text and Sources were updated; superseded text is quoted in full.
- 2026-12-03 (RD-24 pass): Maya Shah's final confirmation of the SOI-03 refinement incorporated ([business-acceptance.md — Final confirmation of the SOI-03 requirements refinement](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md#final-confirmation-of-the-soi-03-requirements-refinement); RD-24 answered).
  - Moved from **Ready for business review** to **Accepted for solution assessment**. Basis: Maya Shah, accountable business/product owner and author of the conditional acceptance, confirms that all three conditions are satisfied, that the SOI-03 refinement is accepted and that the package retains business acceptance. F01-S01 moved for the same reason, so the feature's maturity does not exceed its story's. Every readiness expectation is Supported, and no Blocking or Potentially blocking item is open.
  - Coverage: checked in this pass against Git. Since the comparison Maya Shah relies on, feature.md and user-stories.md changed only in maturity, status, open-item, Sources and History text. The business content she accepted is the current business content.
  - No feature content changed. Only the maturity note, the Stories table and the open-questions text were updated.
  - *Superseded (cause: RD-24 answered).* Maturity, quoted in full: "Ready for business review. This cannot exceed the maturity of story F01-S01. That story's acceptance criteria were refined on 2026-12-03 under Maya Shah's SOI-03 authorization (RD-22). Maya Shah has given conditional acceptance of the refinement. Elena Park's recorded verification shows conditions 1 and 3 satisfied (RD-23), but it explicitly does not cover condition 2, which is not yet shown (RD-24). *Superseded 2026-12-03 (cause: RD-23 answered):* "Maya Shah has given conditional acceptance of the refinement, but its conditions are not yet shown satisfied: Elena Park's verification is not recorded (RD-23)." The earlier business acceptance (RD-21, 2026-12-01) is kept in History. No feature-level scope, rule, required behaviour or acceptance condition changed. See the [working readiness assessment](requirements-readiness-assessment.md). This is a working self-check, not an independent review. *Superseded 2026-12-03 (cause: RD-22, RD-23):* "Accepted for solution assessment. Business acceptance by Maya Shah … (RD-21) and covers the current content. …""
