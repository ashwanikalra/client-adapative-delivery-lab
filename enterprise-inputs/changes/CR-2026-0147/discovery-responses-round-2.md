# CR-2026-0147: Requirements Discovery Responses, Round 2

**Returned by:** Client Delivery Lead
**Recorded:** 2026-11-30
**Responds to:** round 2 of the [requirements discovery log](../../../delivery/CR-2026-0147/requirements/requirements-discovery-log.md), plus RD-05 carried from round 1. The RD numbers are delivery workflow keys, not client identifiers.

Unless an item states otherwise, business decisions below were made by **Maya Shah**, accountable business/product owner for CR-2026-0147 ([owner-confirmation.md](owner-confirmation.md)). Existing servicing rules were confirmed by **Sofia Bennett**, Senior Manager, Debit Card Servicing Operations, the assigned debit-card servicing SME ([discovery-participants.md](discovery-participants.md)). The Client Delivery Lead returned them as confirmed client responses.

Each item is labelled **Established**, **Partially resolved** or **Open**.

## RD-10: Scenario behaviour

**Decided by:** Maya Shah, accountable business/product owner

**Established:** Shared behaviour across the damaged, lost and stolen replacement scenarios:

- an eligible customer can identify the debit card requiring replacement;
- the customer can identify the applicable replacement reason;
- before final submission, the customer is told what will happen to the existing card;
- the customer can submit an eligible replacement request;
- successful submission results in confirmation;
- when the scenario cannot be completed digitally, the customer receives appropriate direction.

**Established:** Scenario-specific business behaviour:

- **Damaged:** The existing card may remain usable while replacement is being processed, subject to existing servicing eligibility rules.
- **Lost:** The existing card must no longer be usable once the lost-card replacement is successfully submitted.
- **Stolen:** The existing card must no longer be usable once the stolen-card replacement is successfully submitted.

**Established:** Scope boundaries:

- This capability is for replacement, not temporary card suspension or a "find my card" journey.
- Reporting a lost or stolen card through this capability means requesting replacement, not merely notifying the bank of card status.
- Expired/expiring cards remain outside scope.
- Do not assume lost and stolen cards have identical servicing or control requirements merely because their customer-visible card treatment is similar.

## RD-12: Debit-card servicing SME

**Established:** The assigned debit-card servicing SME is **Sofia Bennett**, Senior Manager, Debit Card Servicing Operations.

- Sofia is authoritative for existing debit-card servicing rules relevant to this discovery.
- Maya Shah remains accountable for CR-2026-0147 scope and business requirements.

Recorded in [discovery-participants.md](discovery-participants.md).

## RD-11: Eligibility

### Existing servicing rules

**Confirmed by:** Sofia Bennett, debit-card servicing SME

**Established:** An active personal-banking debit card can enter the standard replacement process when:

- the card belongs to the authenticated customer;
- the card is associated with an open personal-banking relationship;
- the card has not already been permanently closed or replaced;
- there is no replacement request already in progress for that card;
- the card is not subject to a servicing restriction requiring staff intervention.

**Established:**

- For damaged-card replacement, the existing card can remain active during the normal replacement period unless another servicing condition requires it to be disabled.
- For lost or stolen replacement, the existing card must become unusable as part of accepting the replacement request.
- "Active card" by itself is not sufficient eligibility.
- Internal servicing conditions requiring assisted handling do not need to be enumerated as individual customer-facing product requirements.

### Resulting business decision

**Decided by:** Maya Shah, accountable business/product owner

**Established:**

- Digital replacement is available only where the existing debit card satisfies the established standard replacement eligibility rules and no servicing condition requires assisted handling.
- If the card does not satisfy that boundary, the customer must be routed appropriately rather than bypassing the servicing restriction.

## RD-13: Unable to complete digitally

**Returned by:** Client Delivery Lead. **The response does not state which role made these decisions.**

**Established:** For an eligibility or servicing restriction:

- tell the customer that the replacement cannot be completed digitally;
- direct the customer to an assisted-servicing option.

**Open:** The exact assisted channel remains open pending appropriate servicing input.

**Established:** For a lost or stolen card that cannot be successfully completed digitally:

- provide clear next-step guidance enabling the customer to obtain prompt assisted service.

**Open:** Exact wording and channel remain open.

**Established:** For other situations where digital replacement cannot be completed:

- provide clear customer-facing guidance;
- do not expose internal processing or technical detail;
- do not communicate that a replacement was requested unless submission actually succeeded.

**Open:** Exact error presentation and wording remain open for later UX elaboration.

**Client readiness position:** RD-13 is sufficiently resolved for current requirements readiness. Exact wording, UX presentation, assisted channels and any control-specific guidance may remain open for the appropriate later activity.

## RD-14: Intake constraints

**Upstream authorization:** The Client Delivery Lead explicitly authorized updating the intake record's "Known assumptions / constraints" placeholder with the following text, and instructed that no additional assumptions be invented:

> Known constraints: The capability must operate within the bank's existing debit-card products and servicing model and is not intended to introduce a new debit-card product or redefine the underlying card product. Human-assisted servicing must remain available for replacement situations that cannot be completed digitally. Other material constraints may be identified through subsequent delivery activities.

Applied to [intake-record.md](intake-record.md) on 2026-11-30.

**Client readiness position:** RD-14 is a non-blocking upstream-artifact maintenance action. It must be completed but does not determine requirements readiness.

## RD-05: Business rationale

**Confirmed and approved by:** Maya Shah, accountable business/product owner

**Established:**

> Debit-card replacement is a routine servicing need for which some customers currently require assisted service. Providing digital self-service for eligible replacement scenarios is intended to improve customer convenience and reduce avoidable assisted-servicing demand while retaining assisted service for situations that cannot appropriately be completed digitally.

**Upstream authorization:** Maya Shah authorized this wording to be added to the intake record. Applied to [intake-record.md](intake-record.md) on 2026-11-30.

## Readiness interpretation

See [client-clarifications.md — Round 2 readiness interpretation](client-clarifications.md#round-2-readiness-interpretation).
