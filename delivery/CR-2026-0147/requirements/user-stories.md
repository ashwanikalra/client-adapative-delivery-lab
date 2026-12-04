# User Stories: CR-2026-0147

**Feature:** [F01](feature.md) · **Template:** [user-story-template.md](../../../enterprise-inputs/templates/user-story-template.md)
**Last updated:** 2026-12-03

> The maturity states below are owned by the requirements-elaboration workflow. They are not client-defined policy or terminology.

## Summary

| Story ID | Title | Maturity | Traces to (FB / BR) | Open items |
|---|---|---|---|---|
| F01-S01 | Request replacement of an existing debit card | Accepted for solution assessment. *Superseded 2026-12-03 (cause: RD-24 answered):* "Ready for business review" | FB-01 to FB-05; BR-01 to BR-05 | Non-blocking: RD-20, RD-15, RD-08, RD-09 (business acceptance recorded: RD-21; SOI-03 refinement accepted: RD-24). *Superseded 2026-12-03 (cause: RD-24 answered):* "Blocking (for Accepted for solution assessment): RD-24 (condition 2 of Maya Shah's conditional acceptance of the SOI-03 refinement). Non-blocking: RD-20, RD-15, RD-08, RD-09." *Superseded 2026-12-03 (cause: RD-23 answered):* "Blocking (for Accepted for solution assessment): RD-23 (Elena Park's verification of the SOI-03 refinement, a condition of Maya Shah's conditional acceptance). Non-blocking: RD-20, RD-15, RD-08, RD-09"  |

## F01-S01: Request replacement of an existing debit card

**Maturity:** Accepted for solution assessment. Business acceptance by Maya Shah, accountable business/product owner, covers the current content. She accepted the content before the SOI-03 refinement on 2026-12-01 (RD-21). On 2026-12-03, F01-S01-AC16 and AC17 were added under her authorization of a targeted refinement (RD-22). She gave conditional acceptance of that refinement. Elena Park's recorded verification shows conditions 1 and 3 (RD-23). Maya Shah has confirmed that all three conditions are satisfied, that the refinement is accepted and that the package retains business acceptance ([business-acceptance.md — Final confirmation of the SOI-03 requirements refinement](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md#final-confirmation-of-the-soi-03-requirements-refinement); RD-24). The story incorporates answers from the accountable business/product owner and the debit-card servicing SME (RD-01 to RD-03, RD-06, RD-10, RD-11, RD-13, RD-17, RD-18, RD-22). Its remaining open items are Non-blocking and may progress into their later activities; the acceptance does not resolve them. See the [working readiness assessment](requirements-readiness-assessment.md). *Superseded 2026-12-03 (cause: RD-24 answered):* the previous maturity statement, "Ready for business review. …", is quoted in full in History (2026-12-03, RD-24 pass).
**Client identifier:** Not yet assigned · **Related feature:** [F01](feature.md) · **Traces to:** FB-01, FB-02, FB-03, FB-04, FB-05

### Story ID

F01-S01 (workflow key). Client identifier not yet assigned.

### Story title

Request replacement of an existing debit card

### User story statement

> As an existing personal-banking customer using authenticated digital banking
> I want to request replacement of my debit card through digital banking when it is damaged, lost or stolen
> So that I can complete an eligible replacement request without requiring assisted servicing

[Client evidence: [intake-record.md — Affected customer/channel, High-level scope, Expected outcome](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); Client decision: RD-01, accountable business/product owner]

### Description / context

Customers who need a replacement debit card currently have limited self-service options and may need to contact the bank or visit a branch [Client evidence: [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]. This story covers the replacement journey: identifying the card and the reason, reviewing and confirming the request (including what will happen to the existing card and where the replacement is expected to be delivered), submitting, and receiving confirmation. It also covers what happens to the existing card, and what happens when the request cannot be completed digitally (FB-01 to FB-05).

The three supported scenarios (BR-01) share one journey and differ in how the existing card is treated (BR-04) [Client decision: RD-10, accountable business/product owner]. They are therefore kept in one story, with scenario-specific acceptance criteria. Lost and stolen stay distinct reasons. They are not assumed to have identical servicing or control requirements [Client decision: RD-10, accountable business/product owner; Unresolved: RD-09].

### Acceptance criteria

- **F01-S01-AC1:** Given an existing personal-banking customer is signed in to authenticated digital banking and makes a replacement request for an existing debit card that meets the eligibility conditions (BR-02), when the request is submitted successfully, then the customer is shown confirmation that the replacement request has been submitted. [Client evidence: [intake-record.md — High-level scope](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); Client decision: RD-02, RD-10, accountable business/product owner]
- **F01-S01-AC2:** Given a customer is signed in to authenticated digital banking, when they make a replacement request, then they can make it for a debit card that is damaged and still in their possession, lost, or stolen (BR-01). [Client decision: RD-01, accountable business/product owner]
- ~~**F01-S01-AC3:**~~ *Superseded 2026-11-30 by F01-S01-AC9 and F01-S01-AC10 (cause: RD-11). See History.*
- **F01-S01-AC4:** Given a customer is making a replacement request through authenticated digital banking, when the request cannot be completed digitally, then the customer is told that the request could not be completed digitally, receives appropriate next-step guidance directing them to an appropriate assisted-servicing channel, and is not shown internal processing or technical failure details (BR-03). [Client decision: RD-03, RD-06, RD-13, accountable business/product owner]
- **F01-S01-AC5:** Given an eligible customer is making a replacement request, when they start it, then they can identify which of their debit cards requires replacement and which replacement reason applies: damaged, lost or stolen (FB-04, BR-01). [Client decision: RD-10, accountable business/product owner]
- ~~**F01-S01-AC6:**~~ *Superseded 2026-11-30 by F01-S01-AC11 (cause: RD-17). See History.*
- **F01-S01-AC7:** Given a damaged-card replacement request has been submitted successfully, when the replacement is being processed, then the existing card can remain active during the normal replacement period, unless another servicing condition requires it to be disabled (BR-04). [Client decision: RD-10, accountable business/product owner; Client evidence: [discovery-responses-round-2.md — RD-11](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-11-eligibility), debit-card servicing SME]
- **F01-S01-AC8:** Given a lost-card or stolen-card replacement request, when it is submitted successfully, then the existing card can no longer be used (BR-04). [Client decision: RD-10, accountable business/product owner; Client evidence: [discovery-responses-round-2.md — RD-11](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-11-eligibility), debit-card servicing SME]
- **F01-S01-AC9:** Given a customer is signed in to authenticated digital banking, when they make a replacement request, then it can be completed digitally only if every eligibility condition in BR-02 is met. [Client decision: RD-02, RD-11, accountable business/product owner]
- **F01-S01-AC10:** Given a card that does not meet BR-02, for example because it has already been permanently closed or replaced, a replacement request is already in progress for it, or a servicing condition requires assisted handling, when the customer attempts a replacement request, then the request is not completed digitally and the customer is routed as in F01-S01-AC4, without the servicing restriction being bypassed (BR-02, BR-03). [Client decision: RD-11, accountable business/product owner; Client evidence: [discovery-responses-round-2.md — RD-11](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md#rd-11-eligibility), debit-card servicing SME] Individual internal servicing conditions are not separate criteria [Client evidence: same source].
- **F01-S01-AC11:** Given a customer has identified the card and the replacement reason, when they reach submission, then they review and confirm the replacement request before it is submitted, and before confirming they can understand which debit card is being replaced, the selected replacement reason, whether the existing card will remain usable or become unusable as a result of the request (BR-04), and the delivery destination currently associated with the replacement, sufficiently to recognize where the replacement card is expected to be delivered (BR-05). [Client decision: RD-10, RD-17, accountable business/product owner]
- **F01-S01-AC12:** Given an eligible replacement request, when it is submitted successfully, then the confirmation informs the customer that the request was successfully submitted, which card/request it relates to, the replacement reason, the relevant status of the existing card, and the expected delivery destination (BR-05). [Client decision: RD-17, accountable business/product owner] No delivery timeframe is presented as part of this criterion; the client has not confirmed one [Client evidence: [discovery-responses-round-3.md — RD-17: Successful-submission confirmation](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#rd-17-successful-submission-confirmation)]. No specific business-level next step is established for the confirmation, and none needs to be established before requirements review [Client decision: RD-18, accountable business/product owner].
- **F01-S01-AC13:** Given a customer is making a replacement request, when submission does not actually succeed, then the customer is not told that a replacement request was submitted (BR-03). [Client decision: RD-13, accountable business/product owner]
- **F01-S01-AC14:** Given a lost-card or stolen-card replacement request, when it cannot be successfully processed digitally, then the customer receives next-step guidance that enables them to obtain prompt assisted service (BR-03). [Client decision: RD-13, accountable business/product owner]
- **F01-S01-AC15:** Given a lost-card or stolen-card replacement request, when the customer is shown that it was successfully accepted, then the existing card is not represented to the customer as continuing to be usable (BR-04). [Client decision: lost/stolen-card business invariant, accountable business/product owner ([discovery-responses-round-3.md — Authority confirmations](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md#authority-confirmations))]
- **F01-S01-AC16:** Given a lost-card or stolen-card replacement request where the existing card has become unusable but replacement acceptance has not succeeded, when the outcome is presented to the customer, then the customer:
  - is not told that the replacement request was successfully accepted;
  - is not told that the existing card remains usable;
  - is informed that the replacement request could not be completed digitally;
  - receives clear guidance to obtain prompt assisted servicing (BR-03);
  - is not left with the impression that the unsuccessful replacement request means the lost or stolen card remains available for normal use.

  [Client decision: RD-22, accountable business/product owner ([solution-design-clarification.md — SOI-03 Business decision](../../../enterprise-inputs/changes/CR-2026-0147/solution-design-clarification.md#business-decision))]
- **F01-S01-AC17:** Given the situation in F01-S01-AC16, when the customer is told about the status of the existing card, then:
  - where the existing card's unusable status is confirmed, the customer is told that the card can no longer be used;
  - where the card's final status is uncertain, neither a usable nor an unusable status is presented to the customer as confirmed.

  [Client decision: RD-22, accountable business/product owner ([solution-design-clarification.md — SOI-03 Business decision](../../../enterprise-inputs/changes/CR-2026-0147/solution-design-clarification.md#business-decision))]

F01-S01-AC16 and AC17 make the lost/stolen partial-failure case explicit. They refine the accepted requirements without changing the accepted business scope. F01-S01-AC4, AC13, AC14 and AC15 continue to apply unchanged. [Client evidence: [solution-design-clarification.md — Relationship to the accepted requirements](../../../enterprise-inputs/changes/CR-2026-0147/solution-design-clarification.md#relationship-to-the-accepted-requirements), stated by Maya Shah]

Unresolved acceptance areas:

- Unresolved acceptance area (Non-blocking, later servicing or UX work): any business-level next steps for the confirmation that later work identifies [Unresolved: RD-20].
- Unresolved acceptance area (Non-blocking, later activity): the exact assisted channel, wording and presentation for each situation [Unresolved: RD-15].

### Related feature

[F01: Request replacement of an existing debit card through digital banking](feature.md)

### Business-rule references

BR-01 (supported scenarios), BR-02 (eligibility), BR-03 (request cannot be completed digitally), BR-04 (existing-card treatment), BR-05 (review before submission and confirmation content). These are defined in [feature.md — Business rules](feature.md#business-rules).

### Error/exception behaviour

When the request cannot be completed digitally, including when the card does not meet BR-02, BR-03 applies (F01-S01-AC4, AC10, AC13, AC14). [Client decision: RD-03, RD-06, RD-11, RD-13, accountable business/product owner] When a lost or stolen card has become unusable but replacement acceptance has not succeeded, F01-S01-AC16 and AC17 also apply. [Client decision: RD-22, accountable business/product owner] The exact channel, wording and presentation stay open for a later activity [Unresolved: RD-15].

### Dependencies

- Existing debit-card servicing capability. [Client evidence: [intake-record.md — Known dependencies](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md)]
- Additional dependencies have not yet been identified [Unresolved: RD-08].

### Open questions / assumptions

No assumptions have been established. Open, all Non-blocking: RD-20, RD-15, RD-08, RD-09. Business acceptance is recorded and covers the current content: RD-21 for the content before the SOI-03 refinement; the SOI-03 refinement is accepted, with all three conditions of the conditional acceptance confirmed satisfied by Maya Shah (RD-23, RD-24) (see [discovery log](requirements-discovery-log.md)). *Superseded 2026-12-03 (cause: RD-24 answered):* "No assumptions have been established. Open, Blocking for Accepted for solution assessment: RD-24 (condition 2 of the SOI-03 conditional acceptance, not covered by Elena Park's verification). RD-23 is answered for conditions 1 and 3. Open, Non-blocking: RD-20, RD-15, RD-08, RD-09. Business acceptance of the earlier content is recorded: RD-21. Conditional acceptance of the SOI-03 refinement is recorded. Conditions 1 and 3 are shown satisfied (RD-23); condition 2 is not yet shown (RD-24) (see [discovery log](requirements-discovery-log.md))." *Superseded 2026-12-03 (cause: RD-23 answered):* "Open, Blocking for Accepted for solution assessment: RD-23 (Elena Park's verification of the SOI-03 refinement, not yet recorded). … Conditional acceptance of the SOI-03 refinement is recorded, with its conditions not yet shown satisfied: RD-23" *Superseded 2026-12-03 (cause: RD-22, RD-23):* "Open, all Non-blocking: RD-20, RD-15, RD-08, RD-09. Business acceptance is recorded: RD-21". *Superseded 2026-12-01 (cause: RD-21):* "Business acceptance is not yet recorded: RD-21".

### History

- 2026-11-30: Created at **Discovery draft**. Basis: intake evidence only.
- 2026-11-30: Moved from **Discovery draft** to **In elaboration**. Basis: answers to RD-01, RD-02, RD-03 and RD-06 were decided by Maya Shah, accountable business/product owner. They are recorded in [discovery-responses-round-1.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md).
- 2026-11-30: Superseded content, replaced from the round-1 answers:
  - *Superseded (cause: RD-01).* User story statement, "I want" line: "I want to request replacement of my existing debit card through digital banking".
  - *Superseded (cause: RD-01, RD-02, RD-03).* Description: "This story covers making the request and confirming it was submitted (FB-01, FB-02). The replacement scenarios it supports [Unresolved: RD-01] and who is eligible [Unresolved: RD-02] are not yet established, so the story is deliberately broad."
  - *Superseded (cause: RD-02).* F01-S01-AC1 wording: "… makes an eligible replacement request for an existing debit card, …". Refined to reference BR-02. The required behaviour is unchanged.
  - *Superseded (cause: RD-01, RD-02, RD-03).* Unresolved acceptance areas: "which replacement scenarios the customer can request [Unresolved: RD-01]"; "eligibility conditions for the customer and the card, and their boundaries [Unresolved: RD-02]"; "what the customer experiences when a request cannot be completed digitally [Unresolved: RD-03]".
  - *Superseded (cause: working check 6, unlinked unresolved value).* Unresolved acceptance area: "what the customer must provide or choose … They will be raised as questions once RD-01 and RD-02 are answered." It is now linked to RD-10.
  - Added: F01-S01-AC2, F01-S01-AC3, F01-S01-AC4; Business-rule references; Error/exception behaviour.
- 2026-11-30: Round-2 answers incorporated ([discovery-responses-round-2.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md), RD-10 and RD-11). Maturity stays **In elaboration** (RD-13, RD-17 Potentially blocking). Superseded content:
  - *Superseded (cause: RD-11), replaced by F01-S01-AC9 and AC10.* F01-S01-AC3: "Given a customer is signed in to authenticated digital banking, when they make a replacement request, then the request is completed digitally only if every eligibility condition in BR-02 is met: the card belongs to that customer, is active and eligible for replacement, and the request concerns a supported scenario."
  - *Superseded (cause: RD-10).* F01-S01-AC1 wording: "… when the request is submitted, then …". Now "submitted successfully", matching RD-10 ("successful submission results in confirmation").
  - *Superseded (cause: RD-10).* Description, second paragraph: "The three supported scenarios (BR-01) are deliberately kept in one story for now. … The story may be refined or split once the behaviour of each scenario is established [Unresolved: RD-10]."
  - *Superseded (cause: RD-10, RD-11, RD-13 response).* Unresolved acceptance areas: "the required behaviour of each scenario … [Unresolved: RD-10]"; "what the customer must provide or choose … [Unresolved: RD-10]" (now RD-17); "the card-status or servicing conditions that make an active card 'eligible for replacement' … [Unresolved: RD-11]"; "the message and the assisted-servicing channel for each reason … [Unresolved: RD-13]" (now split between RD-13 and RD-15).
  - *Superseded (cause: RD-13 response).* Error/exception behaviour: "… The message and the channel for each reason are not yet established [Unresolved: RD-13]."
  - Added: F01-S01-AC5 to AC10; BR-04 reference; traces to FB-04 and FB-05.
- 2026-11-30: Round-3 answers incorporated ([discovery-responses-round-3.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md), RD-13, RD-17, lost/stolen-card business invariant, all decided by Maya Shah, accountable business/product owner). Maturity stays **In elaboration** (RD-18 and RD-19 Potentially blocking). Superseded content:
  - *Superseded (cause: RD-17), replaced by F01-S01-AC11.* F01-S01-AC6: "Given a customer has identified the card and the replacement reason, when they reach final submission, then before submitting they are told what will happen to the existing card for that reason (BR-04)."
  - *Superseded (cause: RD-13).* F01-S01-AC4 wording: "… is directed to an appropriate assisted-servicing channel, and is not shown internal processing or technical failure information (BR-03)."
  - *Superseded (cause: RD-17).* Description: "… identifying the card and the reason, being told what will happen to the existing card, submitting, and receiving confirmation."
  - *Superseded (cause: RD-13, RD-17).* Unresolved acceptance areas: "further behaviour when a request cannot be completed digitally … [Unresolved: RD-13]"; "whether the customer must provide or confirm anything beyond the card and the reason, and whether the confirmation must present anything beyond successful submission [Unresolved: RD-17]".
  - *Superseded (cause: RD-13).* Error/exception behaviour: "Further situation-specific behaviour is not yet established [Unresolved: RD-13]."
  - Added: F01-S01-AC11 to AC15; BR-05 reference; unresolved acceptance area RD-18.
- 2026-12-01: Round-4 answers incorporated ([discovery-responses-round-4.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md): RD-18 decided by Maya Shah, accountable business/product owner; RD-19 provided by the Client Delivery Lead).
  - Moved from **In elaboration** to **Ready for business review**. Basis: RD-18 is decided, so F01-S01-AC12 covers all established confirmation content. RD-19 is answered and Non-blocking. The story's remaining open items (RD-20, RD-15, RD-08, RD-09) are Non-blocking. The readiness assessment shows every expectation Supported except business acceptance (RD-21).
  - *Superseded (cause: RD-18).* Unresolved acceptance area: "which business-level next steps, if any, the confirmation must tell the customer while awaiting replacement [Unresolved: RD-18]."
  - *Superseded (cause: RD-18, RD-19).* Open questions: "Open: RD-18, RD-15, RD-08, RD-09."
  - Added: RD-18 note on F01-S01-AC12 (the criterion itself is unchanged); unresolved acceptance area RD-20.

- 2026-12-01: Business acceptance incorporated ([business-acceptance.md](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md): RD-21, decided by Maya Shah, accountable business/product owner).
  - Moved from **Ready for business review** to **Accepted for solution assessment**. Basis: business acceptance by the required role is recorded in the change folder and covers the current content (unchanged since commit `822b801`), and the working readiness assessment shows every expectation Supported. No acceptance criterion changed.
  - *Superseded (cause: RD-21).* Maturity: "Ready for business review. … Business acceptance by Maya Shah is not yet recorded (RD-21)."; Summary open items: "RD-21 (business acceptance); Non-blocking: RD-20, RD-15, RD-08, RD-09".
- 2026-12-03: SOI-03 targeted refinement applied (RD-22). Decided and authorized by Maya Shah, accountable business/product owner, in [solution-design-clarification.md — SOI-03](../../../enterprise-inputs/changes/CR-2026-0147/solution-design-clarification.md#soi-03-customer-outcome-after-partial-failure). Her conditional acceptance is recorded in [business-acceptance.md](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md#conditional-acceptance-of-the-soi-03-requirements-refinement).
  - Added: F01-S01-AC16 and AC17 (lost/stolen partial-failure outcomes), the note after them, and an Error/exception behaviour sentence referencing them.
  - Unchanged: the story statement, the description, AC1, AC2, AC4, AC5, AC7 to AC15, the business-rule references, the dependencies, the traces to FB-01 to FB-05, and every other field. The feature's scope, FB and BR keys and FACs are also unchanged.
  - Moved from **Accepted for solution assessment** to **Ready for business review**. Basis: acceptance-relevant content changed after the 2026-12-01 acceptance (RD-21). Maya Shah's conditional acceptance keeps the package at Accepted for solution assessment only once its conditions are satisfied. One condition, verification by Elena Park, Business Analyst, is not recorded (RD-23). The earlier acceptance is preserved in the entry above.
  - *Superseded (cause: RD-22, RD-23).* Maturity: "Accepted for solution assessment. …"; Summary open items: "Non-blocking: RD-20, RD-15, RD-08, RD-09 (business acceptance recorded: RD-21)"; Open questions: "Open, all Non-blocking: RD-20, RD-15, RD-08, RD-09. Business acceptance is recorded: RD-21".
- 2026-12-03 (later pass): Elena Park's verification of the SOI-03 refinement incorporated ([soi-03-refinement-verification.md](../../../enterprise-inputs/changes/CR-2026-0147/soi-03-refinement-verification.md); RD-23 answered for conditions 1 and 3). Business-content verification Passed; no correction to F01-S01-AC16 or AC17 is required.
  - Maturity stays **Ready for business review**. Basis: Maya Shah's conditional acceptance keeps Accepted for solution assessment only once all three conditions are satisfied. Elena Park's verification explicitly does not cover condition 2, and no other client record establishes it (RD-24, raised to Maya Shah).
  - No acceptance criterion or story field changed. Only the maturity note, the Summary open items and Open questions / assumptions were updated; their earlier text is quoted in full where superseded.
- 2026-12-03 (RD-24 pass): Maya Shah's final confirmation of the SOI-03 refinement incorporated ([business-acceptance.md — Final confirmation of the SOI-03 requirements refinement](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md#final-confirmation-of-the-soi-03-requirements-refinement); RD-24 answered).
  - Moved from **Ready for business review** to **Accepted for solution assessment**. Basis: Maya Shah, accountable business/product owner and author of the conditional acceptance, confirms that all three conditions are satisfied (condition 2 on the basis of the documented package comparison, which she accepts as sufficient evidence), that the SOI-03 refinement is accepted, and that the package retains business acceptance. No further verification or re-acceptance is required for this refinement.
  - Coverage: checked in this pass against Git. Since that comparison, this file changed only in maturity, Summary open-item, open-question and History text. F01-S01-AC16, AC17 and every other story field are as compared.
  - No acceptance criterion or story field changed.
  - *Superseded (cause: RD-24 answered).* Maturity, quoted in full: "Ready for business review. Business acceptance by Maya Shah, accountable business/product owner, was recorded on 2026-12-01 (RD-21) for the content before the SOI-03 refinement. On 2026-12-03, F01-S01-AC16 and AC17 were added under Maya Shah's authorization of a targeted refinement (RD-22). She has given conditional acceptance of that refinement in [business-acceptance.md — Conditional acceptance of the SOI-03 requirements refinement](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md#conditional-acceptance-of-the-soi-03-requirements-refinement). Under that acceptance, the package retains Accepted for solution assessment once its conditions are satisfied. Elena Park's verification is now recorded ([soi-03-refinement-verification.md](../../../enterprise-inputs/changes/CR-2026-0147/soi-03-refinement-verification.md); RD-23). It confirms that AC16 and AC17 accurately reflect the approved SOI-03 outcomes and need no correction (conditions 1 and 3). It explicitly does not cover condition 2, "No other business behaviour, scope or previously accepted requirement changes" [Unresolved: RD-24]. This workflow does not decide that the conditions are met. *Superseded 2026-12-03 (cause: RD-23 answered):* "Those conditions include verification by Elena Park, Business Analyst, which is not recorded (RD-23). This workflow does not decide that the conditions are met." The story incorporates answers from the accountable business/product owner and the debit-card servicing SME (RD-01 to RD-03, RD-06, RD-10, RD-11, RD-13, RD-17, RD-18, RD-22). Its remaining discovery items, other than RD-23, are Non-blocking. See the [working readiness assessment](requirements-readiness-assessment.md). *Superseded 2026-12-03 (cause: RD-22 refinement applied; RD-23 open):* "Accepted for solution assessment. Business acceptance by Maya Shah … (RD-21) and covers the current content. …""
