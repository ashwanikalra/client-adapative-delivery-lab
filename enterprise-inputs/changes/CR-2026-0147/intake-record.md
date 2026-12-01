# Change Request CR-2026-0147

## Title
Enable customers to request replacement of an existing debit card through digital banking

## Owning business area
Everyday Banking

## Requestor
Digital Banking Product

## Business problem / opportunity
Customers who need to replace an existing debit card currently have limited self-service options and may need to contact the bank or visit a branch. The business would like to provide a digital self-service option for eligible replacement requests.

## Expected outcome
Allow more customers to complete an eligible debit-card replacement request through digital banking without requiring assisted servicing.

## Business rationale
Debit-card replacement is a routine servicing need for which some customers currently require assisted service. Providing digital self-service for eligible replacement scenarios is intended to improve customer convenience and reduce avoidable assisted-servicing demand while retaining assisted service for situations that cannot appropriately be completed digitally.

*Added 2026-11-30 with the wording confirmed and authorized by Maya Shah, accountable business/product owner (see [discovery-responses-round-2.md](discovery-responses-round-2.md), RD-05). The field was previously missing from this record.*

## High-level scope
Add a debit-card replacement capability to the existing authenticated digital-banking experience. The capability is expected to support appropriate replacement requests for existing debit cards and provide the customer with confirmation that the request has been submitted.

## Out of scope
Out of scope: New-card applications; credit-card replacement; routine replacement associated with card expiry or renewal; business-banking debit cards; temporary card suspension; card-location/"find my card" functionality; and status-only lost/stolen reporting where the customer is not requesting card replacement.

Changing the customer's address as part of the debit-card replacement journey.

*Updated 2026-11-30 with explicit client authorization from the Client Delivery Lead, as scope refinements and not a material scope change (see [discovery-responses-round-3.md](discovery-responses-round-3.md), RD-16).*

*Updated 2026-11-30:* The address-change exclusion was added with explicit authorization from Maya Shah, accountable business/product owner (see [discovery-responses-round-3.md — Authority confirmations](discovery-responses-round-3.md#authority-confirmations)). Before that, the field ended with the RD-16 sentence above.

*Superseded 2026-11-30 (RD-16):* The field previously read as a list: "New-card applications; Replacement of credit cards; Routine card expiry/renewal (remains handled by the existing renewal process); Business-banking debit cards". That list had been authorized by the Client Delivery Lead on 2026-11-30 to reflect the exclusions Maya Shah refined during requirements discovery (see [discovery-responses-round-1.md](discovery-responses-round-1.md), RD-04).

*Superseded:* This field originally read: "New-card applications and replacement of credit cards are not part of this request. Other exclusions have not yet been determined."

## Affected customer/channel
Existing personal-banking customers using authenticated digital banking.

## Known affected capability
Debit-card servicing within digital banking. Additional impacted capabilities or systems have not yet been assessed.

## Known dependencies
Existing debit-card servicing capability. Additional dependencies to be identified during analysis.

## Desired timing
Targeted for a future digital-banking release. Detailed delivery timing has not yet been committed.

## Priority
Medium

## Initial change classification
Moderate digital-channel enhancement

## Business owner
Maya Shah, Senior Product Manager, Everyday Banking (owning function: Everyday Banking Product)

*Updated with client authorization after intake. This field originally recorded only the owning function, "Everyday Banking Product". The accountable owner was confirmed by the Client Delivery Lead; see [owner-confirmation.md](owner-confirmation.md).*

## Current status
Accepted for requirements elaboration

## Known assumptions / constraints
Known constraints: The capability must operate within the bank's existing debit-card products and servicing model and is not intended to introduce a new debit-card product or redefine the underlying card product. Human-assisted servicing must remain available for replacement situations that cannot be completed digitally. Other material constraints may be identified through subsequent delivery activities.

*Updated 2026-11-30 with explicit client authorization from the Client Delivery Lead (see [discovery-responses-round-2.md](discovery-responses-round-2.md), RD-14).*

*Superseded:* This field originally read: "To be validated during requirements elaboration."

## Open items
Open items: Supported replacement scenarios and the business eligibility boundary have been established during requirements elaboration. Detailed customer-experience treatment, applicable assisted-servicing guidance, and any additional requirements arising from subsequent solution or control assessment remain subject to progressive refinement.

*Updated 2026-11-30 with explicit client authorization from the Client Delivery Lead (see [discovery-responses-round-3.md](discovery-responses-round-3.md), RD-16).*

*Superseded 2026-11-30 (RD-16):* This field originally read: "Eligibility, supported replacement scenarios, customer journey, exception handling and detailed servicing behaviour have not yet been defined."