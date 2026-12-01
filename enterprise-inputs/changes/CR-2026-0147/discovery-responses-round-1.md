# CR-2026-0147: Requirements Discovery Responses, Round 1

**Returned by:** Client Delivery Lead
**Recorded:** 2026-11-30
**Responds to:** round 1 of the [requirements discovery log](../../../delivery/CR-2026-0147/requirements/requirements-discovery-log.md). The RD numbers are delivery workflow keys, not client identifiers.

The business decisions below were made by **Maya Shah**, accountable business/product owner for CR-2026-0147 ([owner-confirmation.md](owner-confirmation.md)). The Client Delivery Lead returned them as confirmed client responses.

Each item is labelled **Established**, **Partially resolved** or **Open**.

## RD-01: Supported replacement scenarios

**Decided by:** Maya Shah, accountable business/product owner

**Established:** The initial digital scope includes:

- damaged cards where the customer still has the card;
- lost cards;
- stolen cards.

**Established:** Routine card expiry/renewal is excluded. It remains handled by the existing renewal process.

**Open:** Do not assume that the damaged, lost and stolen scenarios have identical business behaviour. Their behaviour remains to be elaborated.

## RD-02: Eligibility

**Decided by:** Maya Shah, accountable business/product owner

**Established:**

- The customer must be an existing personal-banking customer using authenticated digital banking.
- The debit card must belong to that customer, and must be an active card eligible for replacement.
- The request must concern one of the supported scenarios under RD-01.

**Open:** The detailed meaning of "eligible for replacement" is unresolved. The appropriate debit-card servicing SME must confirm the existing card-status or servicing rules.

## RD-03: When a request cannot be completed digitally

**Decided by:** Maya Shah, accountable business/product owner

**Established:** When the request cannot be completed digitally:

- the customer is told that the request could not be completed digitally;
- the customer is directed to an appropriate assisted-servicing channel;
- internal processing or technical failure information is not exposed.

**Open:** No single message or assisted channel is established yet. Both may depend on why the request cannot proceed.

## RD-04: Additional exclusions

**Decided by:** Maya Shah, accountable business/product owner

**Established:** The exclusions are:

- new-card applications (previously established, remains);
- credit-card replacement (previously established, remains);
- routine card expiry/renewal (added);
- business-banking debit cards (added).

**Upstream authorization:** The Client Delivery Lead explicitly authorized updating the intake record so that these refined exclusions are reflected upstream. Applied to [intake-record.md](intake-record.md) on 2026-11-30.

## RD-06: Known constraints

**Decided by:** Maya Shah, accountable business/product owner

**Established:**

- The capability must operate within the bank's existing debit-card products and servicing model. This change does not introduce a new debit-card product or redefine the underlying product.
- Human-assisted servicing must remain available when replacement cannot be completed digitally.

The client instructed that no speculative regulatory, security, fraud or technical constraints be added.

*Note:* No upstream update of the intake record's "Known assumptions / constraints" field was authorized with this response.

## RD-07: Discovery participation

Returned with Maya Shah's business decisions. Participant assignments are recorded in [discovery-participants.md](discovery-participants.md).

**Established:**

- **Business Analyst:** Elena Park, Senior Business Analyst, Digital Banking. Assigned to CR-2026-0147.
- Daniel Mercer, Delivery Lead, coordinates delivery-team assignments such as the BA.
- Everyday Banking Product is responsible for identifying the appropriate debit-card servicing SME.
- A debit-card servicing SME is required.
- Maya Shah remains accountable for the resulting business requirements and scope decisions.

**Open:** No named debit-card servicing SME has been confirmed yet.

## Items not answered in this response

- **RD-05 (business rationale):** No rationale was supplied. The authority to supply it was clarified; see [client-clarifications.md](client-clarifications.md#round-1-process-clarifications).
- **RD-08 and RD-09:** These were not asked in round 1.
