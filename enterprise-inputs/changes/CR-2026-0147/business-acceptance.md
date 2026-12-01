# CR-2026-0147: Business Acceptance of the Requirements Package

**Decided by:** Maya Shah, accountable business/product owner for CR-2026-0147 ([owner-confirmation.md](owner-confirmation.md), [discovery-participants.md](discovery-participants.md))
**Nature of the decision:** Business acceptance of the current requirements package, following Maya Shah's completed business review.
**Relayed by:** The user of this delivery workspace, in session. The relaying role is not stated.
**Recorded:** 2026-12-01. The date Maya Shah gave the acceptance was not stated.
**Responds to:** the business-acceptance request in the [requirements discovery log](../../../delivery/CR-2026-0147/requirements/requirements-discovery-log.md) (RD-21). The references C01, C02 and C03 below are finding IDs from the independent review report [independent-review-001.md](../../../delivery/CR-2026-0147/requirements-reviews/independent-review-001.md) (IR-001-C01, C02, C03). They are delivery workflow keys, not client identifiers, and so are the RD numbers.

**Package accepted:** the acceptance refers to "the current Feature, User Story and Acceptance Criteria package". Identification recorded by the main agent, not stated by Maya Shah: at the time of recording, the current package was [feature.md](../../../delivery/CR-2026-0147/requirements/feature.md) (feature F01) and [user-stories.md](../../../delivery/CR-2026-0147/requirements/user-stories.md) (story F01-S01 and its acceptance criteria). Both are unchanged in the repository since commit `822b801` (current HEAD `afc969c`).

The statements below are recorded as relayed.

## Business acceptance

Maya Shah accepts the current Feature, User Story and Acceptance Criteria package as sufficiently complete and accurate to proceed into solution assessment.

The acceptance is unconditional with respect to requirements readiness.

Maya Shah confirms that:

- the current package accurately represents the intended business capability;
- the remaining deferred/open items may progress into their appropriate later delivery activities;
- C01, C02 and C03 are not conditions of business acceptance;
- this acceptance does not imply that deferred items are resolved;
- this acceptance does not constitute architecture, control, UX or solution-design approval.

## C01: Damaged-card behaviour

No business-requirement change is required before acceptance.

The established requirement remains:

> For an eligible damaged-card replacement, the existing card may remain usable during the replacement period unless an applicable servicing condition requires otherwise.

C01 may remain visible as a refinement consideration but does not block business acceptance.

## C02: Successful submission versus successful acceptance

No change to the established lost/stolen business requirement is required.

The approved invariant remains:

> For a lost or stolen card, successful acceptance of the replacement request means the existing card must no longer be usable.

A lost/stolen replacement must not be represented to the customer as successfully accepted while the existing card is represented as continuing to be usable.

Any later distinction among receipt, validation, acceptance or processing belongs to subsequent solution work.

C02 does not block business acceptance.

## C03: Feature and Story IDs

The absence of external work-management Feature and Story IDs does not prevent business acceptance in this file-based exercise.

The workflow keys provide sufficient traceability.

Do not invent client work-management identifiers.

C03 remains visible rather than being falsely represented as resolved.

## Deferred/open items

The following may continue into later delivery activities while remaining visible and traceable:

- detailed system and dependency analysis;
- applicable control implications;
- exact assisted-servicing channels where dependent on later servicing/control input;
- detailed UX and service refinements already identified for progressive elaboration.
