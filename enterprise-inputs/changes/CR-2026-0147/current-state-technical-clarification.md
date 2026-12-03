# CR-2026-0147: Current-State Technical Clarification

**Provided by:** Client Delivery Lead
**Recorded:** 2026-12-03. The date the Client Delivery Lead provided it, and the date of the clarification round, were not stated.
**Prepared for:** Aisha Rahman, Solution Architect
**Coordinated by:** Daniel Mercer, Delivery Lead
**Attribution of the consolidated sections:** The Client Delivery Lead confirms that the consolidated technical clarification, including "Consolidated clarification outcome" and "Position for Aisha Rahman", is attributed to the Client Delivery Lead's clarification, coordinated through Daniel Mercer (see [Follow-up confirmations](#follow-up-confirmations-2026-12-03)). *Superseded 2026-12-03:* "**Author:** Not stated. The document does not say who wrote the summary sections ("Consolidated clarification outcome", "Position for Aisha Rahman")."
**Scope:** CS-01, CS-02, CS-05 and CSG-004
**Status (as stated):** "Focused clarification completed. Certain control decisions and interface details remain open."
**Accepted as:** authoritative change-specific current-state technical evidence. Decision relayed 2026-12-03 by the user of this delivery workspace; the relaying role is not stated.

This is client-provided evidence, recorded as received. The client describes it as "the findings of a fictional clarification round with the responsible application, platform, identity and control representatives." It describes the current state only and establishes no target architecture or control approval.

**Identifiers.** CS-01, CS-02 and CS-05 are the client's gap IDs from the [Current-State Evidence Pack](current-state-evidence-pack.md#8-current-state-unknowns--evidence-gaps). CSG-004 began as a delivery workflow key in the [current-state assessment](../../../delivery/CR-2026-0147/current-state/current-state-assessment.md#8-current-state-evidence-gaps); the client uses it here as given. All four are kept unchanged.

**Preliminary control input is not approval.** Section 3 records preliminary positions from control functions. The document states: "This is not formal control approval." Nothing in this file is a control approval, architecture approval or decision on the target solution.

## 1. CS-01: Replacement operation exposure

**Participants:** Owen Clarke, Card Servicing API Application Lead; Victor Chen, Debit Card Management Platform Lead.

### Confirmed current-state facts

**Confirmed by:** Owen Clarke and Victor Chen.

The Debit Card Management Platform already supports the following servicing operations:

- **Replacement eligibility assessment:** Determines whether an existing card can enter the standard replacement process.
- **Damaged-card replacement:** Accepts an eligible damaged-card replacement request.
- **Lost/stolen-card replacement:** Accepts an eligible lost/stolen replacement request, including the required treatment of the existing card.
- **Replacement request inquiry:** Retrieves the processing state of an existing replacement request.

These capabilities are currently used through the established assisted-servicing environment.

### Existing interface exposure

The existing Card Servicing API exposes:

| Capability | Current enterprise interface availability |
|---|---|
| Card inquiry | Available to authorized enterprise consumers, including Digital Banking Experience API |
| Replacement eligibility assessment | Available to the assisted-servicing application |
| Damaged-card replacement | Available to the assisted-servicing application |
| Lost/stolen-card replacement | Available to the assisted-servicing application |
| Replacement request inquiry | Available to the assisted-servicing application |

**Confirmed by:** Owen Clarke. The replacement operations are implemented behind the existing enterprise Card Servicing API.

However, availability through an enterprise interface does not mean every enterprise consumer is authorized or enabled to invoke those operations.

*Attribution as stated:* the document attributes the table to no single participant; it sits under the CS-01 participants. The assisted-servicing application is not named.

### Consumer restrictions

*Attribution as stated:* under the CS-01 participants; no individual is named for these statements.

- Current access to replacement operations is restricted to specifically approved servicing consumers.
- The Digital Banking Experience API currently has access to card inquiry but does not have approved consumer access to replacement operations.
- The existing replacement operations also assume certain servicing context supplied by the assisted-servicing application. That context is not identical to the authenticated customer context currently supplied by Digital Banking.

### Interface enhancement

**Confirmed by:** Owen Clarke.

> The underlying replacement operations already exist. However, the current Card Servicing API contract and consumer-access arrangements are not sufficient to support CR-2026-0147 directly from Digital Banking without further work.

For digital-channel consumption, the existing interface would require an enhancement or adaptation of its consumer-facing contract and servicing-context handling.

This is a confirmed current capability gap, not a decision about how the target architecture should address it.

### Remaining gap

The detailed scope of the required interface changes has not yet been established.

**CS-01 status (as stated):** Core capability and exposure constraints confirmed. Detailed interface implications remain for solution assessment.

## 2. CS-02: Lost/stolen transaction boundary

**Participants:** Victor Chen, Debit Card Management Platform Lead; Owen Clarke, Card Servicing API Application Lead.

### Confirmed current behaviour

**Confirmed by:** Victor Chen.

The existing lost/stolen replacement capability is implemented as a coordinated servicing operation, not as one database transaction covering every downstream activity.

Within the existing servicing process:

1. The card-management platform evaluates the applicable servicing conditions.
2. The existing card is moved to a status that prevents further normal card use.
3. The replacement request is accepted into the card-management servicing process.
4. Downstream fulfillment is initiated separately.

### Successful acceptance guarantee

**Confirmed by:** Victor Chen.

> The existing lost/stolen replacement operation does not return a successful acceptance outcome unless the existing card has been successfully made unusable.

This is an established platform behaviour. It supports the business invariant previously approved by Maya Shah ([discovery-responses-round-3.md — Authority confirmations](discovery-responses-round-3.md#authority-confirmations)).

### Partial failure behaviour

**Confirmed by:** Victor Chen, who distinguishes two cases.

**Card-status change cannot be completed**

- The replacement operation does not return successful acceptance.
- The servicing process reports an unsuccessful outcome requiring appropriate handling.

**Card successfully made unusable, but replacement acceptance cannot complete**

- The existing card remains unusable.
- The operation does not report successful replacement acceptance.
- The current assisted-servicing process directs the case for operational follow-up rather than automatically restoring the card to a usable state.

This distinction is important: an unsuccessful replacement outcome does not necessarily mean the existing card remains usable.

### Downstream fulfillment

*Attribution as stated:* under the CS-02 participants; no individual is named.

- Physical-card fulfillment is asynchronous.
- Failure or delay after replacement acceptance does not reverse the fact that the existing lost/stolen card has been made unusable.

### Remaining documentation gap

The high-level behaviour above is confirmed by Victor Chen.

However, detailed internal recovery handling, including all intermediate statuses and operational recovery procedures, is not completely represented in the interface documentation currently available to Aisha Rahman.

Those details should not be invented during architecture assessment.

**CS-02 status (as stated):** Material transaction behaviour confirmed. Detailed recovery semantics remain open.

## 3. CS-05: Authentication and control sufficiency

### Participants and authority

The document names these participants by role and function only. No individual is named for any of them.

| Participant | Function | Authority |
|---|---|---|
| Identity & Access Engineering representative | Enterprise Identity | Existing digital authentication and identity-context capabilities |
| Digital Channel Security representative | Security Architecture | Existing channel security standards and security-design considerations |
| Card Servicing Control representative | Card Operations Controls | Existing servicing-control requirements and applicability |
| Privacy representative | Privacy | Privacy applicability and required privacy assessment |

> The relevant functions have provided preliminary input. This is not formal control approval.

### Existing authentication capability

**Confirmed by:** Identity & Access Engineering (representative not named). Within that function's stated authority: existing digital authentication and identity-context capabilities.

- Digital Banking uses the established enterprise customer-authentication service.
- Authenticated customer/session identity context is available to the Digital Banking Experience API.
- The existing identity framework supports additional customer verification for selected sensitive servicing activities.
- Such verification is not automatically applied to every authenticated digital-banking transaction.
- The existence of that capability does not establish that it is required for this change.

### Existing organizational control expectations

**Confirmed by:** Security Architecture (Digital Channel Security representative, not named). Within that function's stated authority: existing channel security standards and security-design considerations.

The organization has established standards requiring:

- authenticated and appropriately authorized access to customer servicing operations;
- appropriate protection of customer information;
- assessment of sensitive servicing actions to determine whether additional verification is necessary;
- appropriate auditability of customer-initiated servicing actions.

These are existing organizational expectations, not newly introduced requirements for this change. The standards themselves are not supplied in this document.

### Scenario-specific control position

**Preliminary, not approval.** The document does not say which control function gave the positions below; they appear under the collective preliminary input of the functions listed above.

| Scenario | Preliminary control position |
|---|---|
| Damaged-card replacement | Existing authenticated session may be sufficient, subject to formal assessment of the proposed digital servicing journey. |
| Lost-card replacement | Additional verification applicability must be assessed. Existing authenticated session alone has not been approved as sufficient. |
| Stolen-card replacement | Additional verification applicability must be assessed. Existing authenticated session alone has not been approved as sufficient. |

**Confirmed by:** Card Servicing Controls (Card Servicing Control representative, not named). The existing assisted-servicing process has verification procedures, but those procedures cannot simply be assumed equivalent to digital-channel authentication.

### Privacy

**Preliminary position from:** Privacy (representative not named).

- Using existing customer/card/address information within a new digital servicing journey requires an applicability review.
- No conclusion has yet been made that a separate detailed privacy assessment is mandatory.

### Decisions requiring formal assessment

The following remain open:

- Whether additional verification is required for each replacement scenario.
- Whether existing digital authentication satisfies the applicable servicing-control requirements.
- What additional authorization or audit requirements apply to digital replacement.
- Whether a formal privacy assessment is required.
- Whether any specific control conditions must be satisfied before implementation.

**CS-05 status (as stated):** Existing identity capabilities and general control expectations confirmed. Scenario-specific control sufficiency remains open pending formal assessment.

## 4. CSG-004: Replacement-interface outcome semantics

**Participants:** Owen Clarke, Card Servicing API Application Lead; Victor Chen, Debit Card Management Platform Lead.

### Confirmed current outcomes

The existing replacement interface distinguishes these broad outcome categories:

| Outcome | Current meaning | Available to existing assisted consumer? |
|---|---|---|
| Accepted | Replacement request accepted into the servicing process | Yes |
| Eligibility restriction | Card or servicing conditions prevent standard replacement | Yes |
| Validation failure | Request information or servicing context fails validation | Yes |
| Technical failure | The servicing operation cannot complete normally | Yes |

**Confirmed by:** Owen Clarke. These are established interface outcome categories.

### Information available on unsuccessful requests

*Attribution as stated:* under the CSG-004 participants; no individual is named.

- For eligibility restrictions, the assisted-servicing consumer receives a categorized servicing outcome. Some restrictions also have additional operational information intended for servicing staff.
- For validation failures, the consumer receives information identifying the general validation problem.
- For technical failures, the interface distinguishes failure from successful acceptance but does not guarantee that the consumer can infer the final state of every underlying servicing action.

### Lost/stolen successful acceptance

**Confirmed by:** Victor Chen.

- An Accepted outcome for lost/stolen replacement guarantees that the existing card has been made unusable. This is consistent with CS-02.
- However, a non-Accepted outcome does not necessarily guarantee that the existing card remains usable. That distinction must be preserved.

### Current limitations for digital consumers

**Confirmed by:** Owen Clarke.

- The existing outcome model is designed around assisted servicing.
- Some outcome information is intended for trained servicing staff rather than direct customer presentation.
- Not all operational outcome details are currently documented as stable consumer-facing semantics for a digital journey.
- Digital Banking is not currently an approved consumer of the replacement operations.
- The current interface contract does not establish which servicing outcomes can safely be translated into customer-facing guidance without further assessment.

### Remaining gaps

The following are not yet established:

- The exact outcome categories and supporting information that would be available under an approved digital-consumer contract.
- Which existing servicing outcomes require distinct customer guidance.
- Whether additional inquiry or reconciliation information would be needed for uncertain technical outcomes.
- The complete documented recovery semantics for partial failures.

**CSG-004 status (as stated):** Core outcome semantics confirmed. Digital-consumer exposure and detailed recovery behaviour remain open.

## Consolidated clarification outcome

*As stated in the document. Attributed to the Client Delivery Lead's clarification, coordinated through Daniel Mercer (see [Follow-up confirmations](#follow-up-confirmations-2026-12-03)).* *Superseded 2026-12-03:* "author not stated".

| Item | Confirmed | Still open |
|---|---|---|
| CS-01 | Existing replacement capabilities and enterprise interface exposure; digital consumer restrictions | Detailed interface enhancement scope |
| CS-02 | Coordinated lost/stolen servicing behaviour; successful acceptance guarantee; material partial-failure consequences | Detailed recovery/status semantics |
| CS-05 | Existing authentication capabilities and organizational control expectations | Formal scenario-specific authentication, security and privacy applicability decisions |
| CSG-004 | Existing outcome categories; accepted versus unsuccessful semantics; lost/stolen card-status guarantee | Digital-consumer outcome exposure, customer-guidance implications and detailed recovery behaviour |

## Position for Aisha Rahman

*As stated in the document. Attributed to the Client Delivery Lead's clarification, coordinated through Daniel Mercer (see [Follow-up confirmations](#follow-up-confirmations-2026-12-03)).* *Superseded 2026-12-03:* "author not stated".

The clarification round establishes several important current-state facts:

- Replacement capability already exists, but it is not currently exposed or approved for Digital Banking consumption.
- Lost/stolen replacement has a confirmed acceptance guarantee: successful acceptance means the existing card is unusable.
- Partial failures are possible, and unsuccessful replacement does not always mean the existing card remains usable.
- Existing authentication capabilities do not constitute approval for digital debit-card replacement.
- Existing replacement outcomes distinguish major categories, but their suitability for digital consumption remains unestablished.

These findings are sufficient to inform target-state solution assessment without assuming that the existing assisted-servicing interface can simply be reused unchanged.

No target architecture or control approval has been established through this clarification round.

## Follow-up confirmations (2026-12-03)

**Provided by:** Client Delivery Lead. **Recorded:** 2026-12-03, relayed by the user of this delivery workspace (relaying role not stated). The date the Client Delivery Lead gave these was not stated.

### Designated technical representatives

- Owen Clarke, Card Servicing API Application Lead, is the designated technical representative for Card Servicing API matters in CR-2026-0147.
- Victor Chen, Debit Card Management Platform Lead, is the designated technical representative for Card Platform matters in CR-2026-0147.
- They are authoritative for their respective existing systems.
- Neither is the end-to-end Solution Architect or architecture approver.

Recorded in [solution-assessment-participants.md](solution-assessment-participants.md).

### Existing assisted-servicing integration

The Client Delivery Lead confirms that the two previously documented integration descriptions refer to the same path:

> Existing assisted-servicing application → Card Servicing API → Debit Card Management Platform.

- The [Current-State Evidence Pack](current-state-evidence-pack.md) (§3, "Existing assisted-servicing tooling → Debit Card Management Platform") described this generally as an existing enterprise servicing integration.
- This clarification (§1, Existing interface exposure) provides the more specific interface path.
- There is no contradiction between the sources.

### Remaining evidence boundaries

- Functional attribution for the preliminary control input in §3 is sufficient at this stage. That input is not formal control approval.
- The consolidated technical clarification is attributed to the Client Delivery Lead's clarification, coordinated through Daniel Mercer.
- The assisted-servicing application remains unnamed. CSG-003 is preserved as an open evidence gap.
