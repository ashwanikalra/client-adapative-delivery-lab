# CR-2026-0147: Focused Solution Design Clarification

**Provided by:** Client Delivery Lead
**Recorded:** 2026-12-03, relayed by the user of this delivery workspace (relaying role not stated). The date the Client Delivery Lead provided it, and the date of the clarification round, were not stated.
**Prepared for:** Aisha Rahman, Solution Architect
**Coordinated by:** Daniel Mercer, Delivery Lead
**Scope:** SOI-01 through SOI-04
**Status (as stated):** "Clarification completed. Certain engineering details and formal control decisions remain open."
**Accepted as:** authoritative change-specific evidence. Decision relayed 2026-12-03 by the user of this delivery workspace.

This is client-provided evidence, recorded as received. The client describes it as "one focused fictional clarification round with the responsible technical, business and control authorities", whose objective is "to establish what the existing environment supports, clarify required business outcomes, and identify which matters must remain conditional."

**Identifiers.** SOI-01 to SOI-04 began as delivery workflow keys in [solution-open-items.md](../../../delivery/CR-2026-0147/solution-design/solution-open-items.md). The client uses them here as given, and they are kept unchanged. CS-02 and CSG-004 are referenced only as they appear in [current-state-technical-clarification.md](current-state-technical-clarification.md).

**Three kinds of statement are kept separate in this file:**

- **Existing technical capability:** facts confirmed by the named technical representatives about systems as they exist today.
- **Proposed architecture:** nothing in this file proposes or approves a target design. Where a statement confirms that reuse is *feasible*, the source says this "does not constitute approval of a particular target design."
- **Formal approvals:** none are recorded here. SOI-04 is preliminary control-function guidance, "not formal control approval". The Client Delivery Lead states: "This clarification does not approve the Solution Design. Architecture review remains a separate decision, and the formal control functions retain their respective authorities."

The one business decision recorded here is Maya Shah's (SOI-03), including her authorization of a targeted requirements refinement. That authorization is recorded; the refinement itself has not been applied.

## SOI-01: Existing replacement interface and servicing context

**Authorities:** Owen Clarke, Card Servicing API Application Lead; Victor Chen, Debit Card Management Platform Lead.

### Confirmed technical facts: required servicing context

*Attribution as stated:* under the SOI-01 authorities; the table is not attributed to one of them individually.

The existing replacement operations require the following servicing context:

| Required context | Current source / expectation |
|---|---|
| Customer identity | Customer identity associated with the debit card and servicing request |
| Card identity | Existing debit card being replaced |
| Replacement reason | Supported damaged, lost or stolen replacement reason |
| Servicing authorization context | Information establishing that the invoking consumer is authorized to perform the servicing operation |
| Servicing origin | Identification of the channel or servicing application initiating the request |
| Delivery information | Maintained customer delivery-address information obtained through the established servicing process |

**Confirmed by:** Owen Clarke. The existing operations do not inherently require a human employee to initiate replacement. However, the current consumer contract and authorization arrangements were established for assisted-servicing applications.

### Context available from Digital Banking

*Attribution as stated:* under the SOI-01 authorities; no individual is named.

The existing authenticated Digital Banking environment can provide:

- authenticated customer identity context;
- identification of the selected debit card;
- the customer-selected replacement reason;
- an identifiable digital-channel origin.

The existing digital session does not, by itself, establish that the consumer has been approved to perform replacement servicing. That remains subject to consumer authorization and applicable control requirements.

### Acceptance behaviour

**Confirmed by:** Victor Chen.

- The existing replacement operation returns an Accepted outcome during the initiating servicing interaction when the replacement request has been successfully accepted.
- This is distinct from downstream physical-card fulfillment, which remains asynchronous.
- For lost/stolen replacement, Accepted retains the previously established guarantee that the existing card has been made unusable.

### Delivery address

*Attribution as stated:* under the SOI-01 authorities; no individual is named.

- The replacement process requires delivery-address information.
- The current assisted-servicing process obtains it from the maintained customer profile.
- The underlying replacement operation does not require the customer to enter a new address during replacement.
- The applicable rules for an unsuitable or unavailable maintained address remain a servicing consideration.

### Platform changes

- **Confirmed by Victor Chen:** the existing Debit Card Management Platform supports the established damaged, lost and stolen replacement operations without requiring a new core replacement capability.
- **Confirmed by Owen Clarke:** the existing Card Servicing API consumer contract and authorization arrangements are not currently sufficient for Digital Banking consumption.
- The platform capability can be reused through the existing enterprise servicing interface, subject to the necessary consumer-facing contract and authorization changes.

> This confirms technical reuse feasibility. It does not constitute approval of a particular target design.

**SOI-01 status (as stated):** Material technical questions resolved. Detailed contract and authorization changes remain for subsequent design.

## SOI-02: Outcome handling and partial failure

**Authorities:** Owen Clarke; Victor Chen.

### Confirmed outcome categories

**Confirmed by:** Owen Clarke.

The existing servicing interface distinguishes:

- Accepted
- Eligibility restriction
- Validation failure
- Technical failure

These categories are established for existing assisted-servicing consumers. They can be made available as distinct outcomes to an appropriately authorized digital consumer through the servicing interface.

The precise consumer contract and permitted supporting information have not yet been finalized.

### Lost/stolen partial failure

**Confirmed by:** Victor Chen.

- An Accepted outcome guarantees the existing card has been made unusable.
- A non-Accepted outcome does not guarantee the existing card remains usable.
- Where card-status change succeeds but replacement acceptance fails, the card remains unusable and the case requires operational follow-up.

### Can the consumer determine the card's final status?

*Attribution as stated:* under the SOI-02 authorities; no individual is named.

Not reliably from the replacement outcome alone.

- The existing interface does not provide a universal guarantee that every technical-failure response contains the final card status.
- The authoritative card status remains with the Debit Card Management Platform.

### Is replacement-request inquiry sufficient?

**Confirmed by:** Owen Clarke and Victor Chen.

- The existing replacement-request inquiry can establish the state of a replacement request where a request has been successfully recorded and is identifiable.
- It cannot always establish the complete outcome of a partial failure where the card-status change occurred but replacement acceptance was not completed.

> Therefore: Replacement-request inquiry alone is not sufficient to resolve every uncertain lost/stolen replacement outcome. That is a confirmed limitation of the existing capability.

### Existing operational follow-up

*Attribution as stated:* under the SOI-02 authorities (Owen Clarke, Victor Chen); no individual is named. The ownership statement about Sofia Bennett's organization appears in this section, not in Sofia Bennett's own input under SOI-03.

The assisted-servicing process has an operational exception-handling path for cases where:

- the existing card has been made unusable;
- replacement acceptance could not complete; or
- the final servicing outcome requires investigation.

These cases are referred to Card Servicing Operations for investigation and appropriate servicing follow-up.

Sofia Bennett's organization owns the business-operational handling of these cases.

### Remaining engineering details

The following remain open:

- detailed consumer-facing outcome contract;
- permitted operational information for digital consumers;
- exact recovery/reconciliation interaction details;
- detailed handling of uncertain outcomes;
- operational integration details for exception referral.

**SOI-02 status (as stated):** Material outcome and partial-failure semantics resolved. Detailed engineering and operational integration remain open.

## SOI-03: Customer outcome after partial failure

**Business authority:** Maya Shah, Senior Product Manager, Everyday Banking.
**Servicing authority:** Sofia Bennett, Senior Manager, Debit Card Servicing Operations.

### Servicing input

**Confirmed by:** Sofia Bennett.

- An unsuccessful lost/stolen replacement can leave the existing card unusable.
- In that situation, the customer may need assisted servicing to complete the replacement.
- The existing operational process supports escalation to Card Servicing Operations.

### Business decision

**Decided by:** Maya Shah.

If the existing lost/stolen card has become unusable but replacement acceptance has not succeeded, the required customer outcomes are:

- Do not communicate successful replacement acceptance.
- Do not tell the customer that the existing card remains usable.
- Inform the customer that the replacement request could not be completed digitally.
- Provide clear guidance to obtain prompt assisted servicing.
- Where the existing card's unusable status is confirmed, communicate that the card can no longer be used.
- Where the card's final status is uncertain, do not present either usable or unusable status as confirmed.

Maya Shah also confirms:

> The customer must not be left with the impression that an unsuccessful replacement request means their lost or stolen card remains available for normal use.

### Relationship to the accepted requirements

**Stated by:** Maya Shah (the document places this under her business decision).

This refines the accepted requirements but does not change the accepted business scope. The previously accepted requirements ([business-acceptance.md](business-acceptance.md)) already established that:

- successful lost/stolen acceptance means the existing card is unusable;
- unsuccessful digital replacement requires appropriate assisted-service guidance;
- successful acceptance must not be communicated unless it occurred.

The newly confirmed partial-failure behaviour makes an important exception case explicit.

### Authorization for a targeted requirements refinement

**Authorized by:** Maya Shah.

Maya Shah approves a targeted refinement to the applicable User Story and Acceptance Criteria to capture these outcomes.

> This is not authorization to redesign the journey or introduce additional replacement scenarios.

*Updated 2026-12-03:* Maya Shah has since confirmed conditional business acceptance of this refinement, with no separate full re-acceptance required if its conditions are met. See [business-acceptance.md — Conditional acceptance of the SOI-03 requirements refinement](business-acceptance.md#conditional-acceptance-of-the-soi-03-requirements-refinement). Who applies the refinement is still not stated. *Superseded 2026-12-03 (cause: Maya Shah's conditional acceptance):* "*Not stated:* who applies the refinement, and whether Maya Shah's authorization also stands as business acceptance of the refined package or a further acceptance is expected. The Requirements Readiness Standard says business acceptance "does not permanently freeze requirements" and does not address re-acceptance."

**SOI-03 status (as stated):** Business outcome resolved. Targeted requirements refinement authorized.

## SOI-04: Authentication and controls

**Authorities consulted** (by function; no individual is named):

- Identity & Access Engineering
- Digital Channel Security Architecture
- Card Servicing Controls
- Privacy

> The following represents preliminary control-function guidance, not formal control approval.

The positions below are attributed to the consulted functions collectively. The document does not say which function gave which statement.

### Can the architecture proceed with conditional additional verification?

Yes, for provisional solution assessment and design refinement.

- The control representatives do not require Aisha Rahman to assume that additional verification is mandatory for every replacement scenario.
- However, they also do not authorize the design to assume that the existing authenticated session is sufficient for all scenarios.
- The design must preserve the ability to satisfy whatever verification requirements the formal control assessment establishes.

> This is an architecture assessment condition, not a decision to introduce a particular verification mechanism.

### Existing controls that would invalidate the proposed direction

Based on the high-level approach described during this clarification, the consulted representatives have not identified an established control that inherently prohibits authenticated digital debit-card replacement using existing enterprise servicing capabilities.

> That is not equivalent to approving the proposed architecture.

The control representatives have not completed their assessment of the detailed solution.

### Formal assessment questions

| Area | Requires formal determination |
|---|---|
| Authentication | Whether additional customer verification is required for damaged, lost or stolen replacement |
| Authorization | Required authorization conditions for the digital consumer invoking replacement servicing |
| Audit | Required evidence of customer initiation, replacement reason, servicing outcome and relevant control events |
| Security | Whether the proposed servicing interactions and handling of sensitive information satisfy applicable security standards |
| Privacy | Whether the new digital use of customer/card/address information requires additional privacy assessment or conditions |

### Before architecture approval

The control representatives expect:

- the proposed solution's identity and authorization boundaries to be described;
- the significant servicing actions and relevant data movement to be identified;
- the proposed treatment of additional verification to be sufficiently understood for architectural review;
- the relevant formal control-assessment activities and accountable functions to be identified;
- no known unresolved control issue that could fundamentally invalidate the architecture.

The exact verification requirement may remain conditional at architecture review, provided the architecture reviewers and relevant control functions agree that its eventual determination will not require a fundamental redesign.

> That agreement has not yet been granted.

### Before implementation

- Applicable control requirements must be formally determined and incorporated before the affected functionality is implemented or enabled.
- The appropriate control functions retain authority over their required assessments and approvals.

**SOI-04 status (as stated):** Provisional design can proceed. Formal control applicability and approval remain outstanding.

## Consolidated clarification outcome

*As stated in the document, under the Client Delivery Lead's clarification coordinated through Daniel Mercer.*

| Item | Outcome | Remaining condition |
|---|---|---|
| SOI-01 | Existing replacement capability is reusable; initiating interaction returns Accepted; servicing context clarified | Detailed interface contract and consumer authorization |
| SOI-02 | Outcome categories, partial-failure limitations and operational ownership confirmed | Detailed recovery/reconciliation and exception-handling integration |
| SOI-03 | Maya approves customer outcomes for partial failures | Apply targeted requirements/acceptance-criteria refinement |
| SOI-04 | No known categorical control prohibition; provisional design may continue | Formal control assessment and agreement on architecture-review conditions |

## Client Delivery Lead position

**Stated by:** Client Delivery Lead.

Aisha Rahman has enough information to perform the one planned revision of the provisional Solution Design. The Client Delivery Lead would expect that revision to:

- reflect the confirmed existing platform and interface capabilities;
- preserve the distinction between successful acceptance and uncertain/unsuccessful outcomes;
- incorporate the approved business clarification through the authoritative requirements artifacts;
- retain formal control decisions as open conditions rather than treating preliminary guidance as approval.

> This clarification does not approve the Solution Design. Architecture review remains a separate decision, and the formal control functions retain their respective authorities.

The Client Delivery Lead does not see a need for another broad discovery round before the planned revision.

*Recording note:* the statement that the revision can proceed is a delivery-progression position. It is not architecture approval, design-owner endorsement or control approval.
