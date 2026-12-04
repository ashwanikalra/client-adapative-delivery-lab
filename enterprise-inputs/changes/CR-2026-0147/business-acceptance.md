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

## Conditional acceptance of the SOI-03 requirements refinement

**Decided by:** Maya Shah, accountable business/product owner for CR-2026-0147.
**Relayed by:** The user of this delivery workspace, in session. The relaying role is not stated.
**Recorded:** 2026-12-03. The date Maya Shah gave this confirmation was not stated.
**Relates to:** the targeted User Story and Acceptance Criteria refinement Maya Shah authorized under SOI-03 in [solution-design-clarification.md](solution-design-clarification.md#authorization-for-a-targeted-requirements-refinement). SOI-03 is a delivery workflow key used by the client as given.

**Status at recording:** the conditions below are not yet satisfied. The refinement has not been applied, and no verification by Elena Park has been recorded.

*Updated 2026-12-03:* the refinement was applied on 2026-12-03 as F01-S01-AC16 and AC17. Elena Park's verification is now recorded in [soi-03-refinement-verification.md](soi-03-refinement-verification.md): business-content verification Passed, without a full-package comparison. This note does not determine whether the conditions are satisfied.

*Updated 2026-12-03:* Maya Shah has since confirmed that all three conditions are satisfied. See [Final confirmation of the SOI-03 requirements refinement](#final-confirmation-of-the-soi-03-requirements-refinement). The "Status at recording" line above describes the position when this section was first recorded, and is no longer current.

The statements below are recorded as relayed.

Maya Shah confirms conditional business acceptance of the SOI-03 requirements refinement. A separate full business re-acceptance is not required, provided:

1. The revised User Story and Acceptance Criteria accurately reflect the partial-failure outcomes approved under SOI-03.
2. No other business behaviour, scope or previously accepted requirement changes.
3. Elena Park, Business Analyst, verifies the refinement was correctly incorporated and records that verification.

Once these conditions are satisfied, the requirements package retains Accepted for solution assessment status.

If the refinement introduces additional business behaviour or changes an existing requirement's meaning, explicit approval from Maya Shah is required.

This authorization applies only to SOI-03.

*Not stated:* where Elena Park's verification is to be recorded, and who applies the refinement.

## Final confirmation of the SOI-03 requirements refinement

**Decided by:** Maya Shah, accountable business/product owner for CR-2026-0147.
**Relayed by:** The user of this delivery workspace, in session. The relaying role is not stated.
**Recorded:** 2026-12-03. The date Maya Shah gave this confirmation was not stated.
**Responds to:** RD-24 in the [requirements discovery log](../../../delivery/CR-2026-0147/requirements/requirements-discovery-log.md), which asked about condition 2 of the [conditional acceptance](#conditional-acceptance-of-the-soi-03-requirements-refinement) above. RD-24 is a delivery workflow key, used as given.

**Evidence Maya Shah relies on:**

- Elena Park's verification: [soi-03-refinement-verification.md](soi-03-refinement-verification.md) (conditions 1 and 3).
- The documented Git comparison: [soi-03-package-comparison.md](../../../delivery/CR-2026-0147/requirements-change-verification/soi-03-package-comparison.md) (condition 2). This is a delivery analysis by the main agent, not client evidence in itself. Maya Shah's acceptance of it as sufficient evidence is the client decision recorded here.

*Main agent's note, not stated by Maya Shah:* the comparison was made on 2026-12-03 against the uncommitted SOI-03 refinement. A requirements-elaboration pass afterwards changed only maturity, status, traceability and history text in the requirements artifacts. It did not change any acceptance criterion, story field or feature content.

The statements below are recorded as relayed.

Maya Shah confirms that:

- She accepts the documented Git comparison as sufficient evidence that condition 2 of her conditional acceptance is satisfied.
- Elena Park's verification confirms that AC16 and AC17 accurately reflect the approved SOI-03 outcomes.
- The Git comparison established that AC16 and AC17 were the only business-content additions.
- Other changes were limited to maturity, traceability, status and history.
- All three conditions of her conditional acceptance are now satisfied.
- RD-24 is closed.
- The SOI-03 refinement is accepted.
- The CR-2026-0147 requirements package retains business acceptance.
- No further verification or business re-acceptance is required for this specific refinement.
