# CR-2026-0147: Requirements Discovery Responses, Round 3

**Returned by:** Client Delivery Lead
**Recorded:** 2026-11-30
**Responds to:** round 3 of the [requirements discovery log](../../../delivery/CR-2026-0147/requirements/requirements-discovery-log.md) (RD-13, RD-16, RD-17), plus the lost/stolen business-event interpretation. The RD numbers are delivery workflow keys, not client identifiers.

The Client Delivery Lead returned these as the final business confirmations for the current requirements-elaboration round. Each section records the decision authority exactly as the Client Delivery Lead stated it. Where a section names no decision-maker, none is added here.

## RD-13: Fallback behaviour authority

**Decided by:** Maya Shah, as accountable business owner, approves these as business requirements:

- when digital replacement cannot be completed, the customer receives appropriate next-step guidance;
- where a lost or stolen replacement cannot be successfully processed digitally, the guidance must enable the customer to obtain prompt assisted service;
- customer-facing messaging must not expose internal processing or technical failure details;
- the customer must not be told that a replacement request was submitted unless submission actually succeeded.

Servicing, UX or control participants may influence how these outcomes are satisfied. They do not have authority to silently change these established business outcomes. Any business-requirement change comes back to Maya.

## RD-17: Information before submission

**Decided by:** Maya Shah. Maya requires the customer to review and confirm the replacement request before submitting it.

Before confirmation, the customer must be able to understand:

- which debit card is being replaced;
- the selected replacement reason;
- whether the existing card will remain usable or become unusable as a result of the request;
- the delivery destination currently associated with the replacement, sufficiently for the customer to recognize where the replacement card is expected to be delivered.

Changing the customer's address as part of replacement is outside the scope of this capability.

Do not define the separate process for correcting delivery information here.

## RD-17: Successful-submission confirmation

**Decision authority:** Maya Shah approved these as business requirements in the [authority confirmations](#authority-confirmations) below, in the wording recorded there.

*Superseded 2026-11-30:* "As returned by the Client Delivery Lead. This section does not itself name the deciding role."

As originally returned, after successful submission, the customer must be told:

- that the replacement request was successfully submitted;
- which card/request the confirmation relates to;
- the replacement reason;
- the status of the existing card relevant to the scenario;
- the expected delivery destination;
- any business-level next step the customer needs to understand while waiting for the replacement.

Do not establish screen layout, exact wording, technical status information or an unconfirmed delivery timeframe.

## RD-16: Authorized intake updates

**Authorized by:** Client Delivery Lead.

### Out of scope

The Client Delivery Lead explicitly authorizes updating the intake record to:

> Out of scope: New-card applications; credit-card replacement; routine replacement associated with card expiry or renewal; business-banking debit cards; temporary card suspension; card-location/"find my card" functionality; and status-only lost/stolen reporting where the customer is not requesting card replacement.

These are scope refinements, not a material scope change.

Applied to [intake-record.md](intake-record.md) on 2026-11-30.

### Open items

The Client Delivery Lead explicitly authorizes replacing the outdated Open items wording with:

> Open items: Supported replacement scenarios and the business eligibility boundary have been established during requirements elaboration. Detailed customer-experience treatment, applicable assisted-servicing guidance, and any additional requirements arising from subsequent solution or control assessment remain subject to progressive refinement.

Applied to [intake-record.md](intake-record.md) on 2026-11-30.

## Lost/stolen business-event interpretation

**Decision authority:** Maya Shah approved the business requirement and the invariant in the [authority confirmations](#authority-confirmations) below, in the wording recorded there. The approved invariant wording replaces the invariant below. The interpretation statement and the instruction not to decompose the internal sequence remain as the Client Delivery Lead returned them.

*Superseded 2026-11-30:* "As returned by the Client Delivery Lead. This section does not itself name the deciding role."

For requirements purposes, Maya Shah's "successfully submitted" and Sofia Bennett's "accepted replacement request" describe the same business boundary.

Use this business requirement:

> For a lost or stolen card, successful acceptance of the replacement request means the existing card must no longer be usable.

Do not decompose the internal sequence of submission, acceptance and card-status processing during requirements elaboration.

*Superseded 2026-11-30 by Maya Shah's approved invariant (see [authority confirmations](#authority-confirmations)):* "**Business invariant:** A successful lost/stolen replacement must never be represented to the customer as accepted while the existing card is represented as continuing to be usable."

## Authority confirmations

**Provided by:** Client Delivery Lead, 2026-11-30, as the final authority confirmations for CR-2026-0147.

### 1. Successful-submission confirmation (RD-17)

**Decided by:** Maya Shah, as accountable business owner, approves these as business requirements.

After successful submission, the customer must be informed:

- that the replacement request was successfully submitted;
- which card/request the confirmation relates to;
- the replacement reason;
- the relevant status of the existing card;
- the expected delivery destination;
- any required business-level next step while awaiting replacement.

### 2. Lost/stolen-card business invariant

**Decided by:** Maya Shah, based on the existing servicing rules supplied by Sofia Bennett (debit-card servicing SME).

Maya Shah approves:

> For a lost or stolen card, successful acceptance of the replacement request means the existing card must no longer be usable.

Maya also approves:

> A lost/stolen replacement must not be represented to the customer as successfully accepted while the existing card is represented as continuing to be usable.

### 3. Address-change scope boundary

**Decided by:** Maya Shah confirms that changing the customer's address as part of the debit-card replacement journey is outside scope.

**Upstream authorization:** Maya Shah explicitly authorizes updating the intake record's Out of scope field to include: "Changing the customer's address as part of the debit-card replacement journey." Applied to [intake-record.md](intake-record.md) on 2026-11-30.

## Readiness interpretation

See [client-clarifications.md — Round 3 readiness interpretation](client-clarifications.md#round-3-readiness-interpretation).
