# Independent Requirements Review IR-001: CR-2026-0147

> Independent review by the requirements-reviewer subagent, in a context separate from the
> requirements-elaboration workflow. It is advisory. It is not business acceptance, does not
> change requirements maturity, and its observations are not requirements.

**Run ID:** IR-001 · **Review date:** 2026-12-01
**Change request:** CR-2026-0147: Enable customers to request replacement of an existing debit card through digital banking
**Classification:** Moderate digital-channel enhancement ([intake-record.md — Initial change classification](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); rationale in [client-clarifications.md — Initial classification rationale](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#initial-classification-rationale))
**Business authority for this change:** Accountable business/product owner: Maya Shah, Senior Product Manager, Everyday Banking ([owner-confirmation.md](../../../enterprise-inputs/changes/CR-2026-0147/owner-confirmation.md)); holds scope, business-rule and acceptance authority under the [Requirements Discovery Guidance](../../../enterprise-inputs/guidance/requirements-discovery-guidance.md). Debit-card servicing SME: Sofia Bennett (authoritative for existing servicing rules, not scope). Delivery Lead: Daniel Mercer (coordination; not business-rule authority). Business Analyst: Elena Park. UX and Technology Representatives: Not established. Control participants: none added; control functions determine their own applicability ([discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md)). The Client Delivery Lead provides readiness positions and has authorized intake updates for this change; client evidence does not say whether the Client Delivery Lead is the same person as Daniel Mercer.
**Recommendation:** No blocking findings
**Report audience:** Not defined in client guidance for independent requirements review reports (see IR-001-G01).

## 1. State reviewed

| Artifact (link) | Declared maturity | Last updated | Story / item IDs |
|---|---|---|---|
| [feature.md](../requirements/feature.md) | Ready for business review (workflow-owned term) | 2026-12-01 | F01; FB-01 to FB-05; BR-01 to BR-05; FAC-1 to FAC-3 |
| [user-stories.md](../requirements/user-stories.md) | F01-S01: Ready for business review (workflow-owned term) | 2026-12-01 | F01-S01; AC1, AC2, AC4, AC5, AC7 to AC15 current; AC3, AC6 superseded |
| [requirements-discovery-log.md](../requirements/requirements-discovery-log.md) | Not applicable | 2026-12-01 | RD-01 to RD-21 (open: RD-08, RD-09, RD-15, RD-20, RD-21) |

State identifier: commit `822b801` on branch `feature/requirements-elaboration-skill`, as given in the delegating prompt. The prompt states, and the environment's git snapshot is consistent with, no uncommitted changes under `enterprise-inputs/` or `delivery/` (only untracked `.claude/agents/` and `.claude/hooks/`).

Previous review reports present in `delivery/CR-2026-0147/requirements-reviews/`: none.

## 2. Sources and applicable standards

| Ref | Source (link) | Type | Applicability to this change and to requirements review |
|---|---|---|---|
| RRS | [requirements-readiness-standard.md](../../../enterprise-inputs/standards/requirements-readiness-standard.md) | Standard | Established for moderate digital-channel enhancements; applied to this change by [client-clarifications.md — Requirements elaboration](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#requirements-elaboration). Governs readiness. |
| RQG | [requirements-quality-guidance.md](../../../enterprise-inputs/guidance/requirements-quality-guidance.md) | Guidance | Established for moderate digital-channel enhancements; applied to this change by client-clarifications. Governs evidence, testability, duplication, traceability. |
| RDG | [requirements-discovery-guidance.md](../../../enterprise-inputs/guidance/requirements-discovery-guidance.md) | Guidance | Applies generally to requirements discovery; applied to this change. Governs roles and decision authority. |
| FT | [feature-template.md](../../../enterprise-inputs/templates/feature-template.md) | Template | Established for moderate digital-channel enhancements. Governs feature structure. |
| UST | [user-story-template.md](../../../enterprise-inputs/templates/user-story-template.md) | Template | Established for moderate digital-channel enhancements. Governs story and acceptance-criteria structure. |
| DP | [delivery-principles.md](../../../enterprise-inputs/guidance/delivery-principles.md) | Guidance | Applies across delivery activities. Governs upstream integrity, progressive resolution of open items and information history. |
| CCM | [initial-change-classification-model.md](../../../enterprise-inputs/standards/initial-change-classification-model.md) | Standard | Defines the classification; confirms architecture and control-applicability assessments are expected later. Context for deferrals. |
| CR | [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md) | Change-specific (intake, updated with authorization) | Originating request; current positions per superseded markers. |
| CC | [client-clarifications.md](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md) | Change-specific | Applicability of requirements material; readiness positions rounds 2 to 4; open-item handling. |
| OC | [owner-confirmation.md](../../../enterprise-inputs/changes/CR-2026-0147/owner-confirmation.md) | Change-specific | Accountable owner. |
| DPT | [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md) | Change-specific | Role holders. |
| DR1–DR4 | [round 1](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md), [round 2](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md), [round 3](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md), [round 4](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md) | Change-specific discovery responses | Decisions with recorded authority; superseded markers respected. |

Material considered but not applied:

- [intake-readiness-standard.md](../../../enterprise-inputs/standards/intake-readiness-standard.md): scoped to entry into requirements elaboration, not to requirements review.
- [intake-review-guidance.md](../../../enterprise-inputs/guidance/intake-review-guidance.md): defines observation types, domain-observation conduct and audience for **intake** review. No client evidence extends it to requirements review. Its principles were not used as client rules for this review (see IR-001-G01).
- [change-request-template.md](../../../enterprise-inputs/templates/change-request-template.md): governs the intake record, not requirements artifacts. Read only to the extent needed to understand upstream corrections.
- The audience defined in CC for the **working Requirements Readiness Assessment** is not applied to this report; it is scoped to that artifact.
- `enterprise-inputs/changes/CR-2026-0193/`: a different change; not used.

## 3. Summary

> The categories, severities and recommendation terms below are owned by the requirements-reviewer workflow for organizing this review. They are not client-defined policy.

**Recommendation: No blocking findings.** The feature and story are supported by client evidence with recorded decision authority, trace CR-2026-0147 → F01 → F01-S01 → acceptance criteria, reflect the authorized upstream intake updates, and keep open items explicit with coordination accountability in line with the client's change-specific expectations (CC Round 4; DR4 RD-19). No finding prevents an applicable readiness expectation from being met, other than the business acceptance that the Requirements Readiness Standard reserves to Maya Shah and that is still outstanding (RD-21). That is expected at this stage and is not a finding. One significant clarification (testable treatment of the existing card in the damaged scenario) and minor items are suitable for the business review with Maya Shah or for housekeeping correction. This is not acceptance.

| Category | Blocking | Significant | Minor | Total |
|---|---|---|---|---|
| F Confirmed defect | 0 | 0 | 1 | 1 |
| C Clarification needed | 0 | 1 | 2 | 3 |
| G Enterprise guidance gap/conflict | 0 | 0 | 1 | 1 |
| D Domain observation | n/a | n/a | n/a | 3 |
| L Legitimately deferred | n/a | n/a | n/a | 4 |

## 4. Findings: standards and evidence based

### IR-001-C01: Damaged-card existing-card treatment is stated permissively, limiting testability

- **Category / severity:** Clarification needed / Significant
- **Location:** [feature.md](../requirements/feature.md) BR-04 (Damaged bullet), FB-05, FAC-3; [user-stories.md](../requirements/user-stories.md) F01-S01-AC7, and by dependency AC11 and AC12 (what the customer is told about the existing card)
- **Finding:** For damaged cards, BR-04 says the existing card "may remain usable … unless another servicing condition requires it to be disabled", and AC7 says the card "can remain active during the normal replacement period, unless another servicing condition requires it to be disabled". Neither states the expected default outcome a tester should observe, nor what the customer is told before confirmation (AC11: "whether the existing card will remain usable or become unusable") when a servicing condition would disable it. The accountable owner's wording ("may remain usable … subject to existing servicing eligibility rules") and the SME's wording ("can remain active … unless another servicing condition requires it to be disabled") are faithfully reproduced, so this is not an unsupported requirement. Whether the business outcome is "remains usable by default" cannot be confirmed from the evidence. AC7 also uses the SME's term "active", while BR-04, AC11 and Maya Shah's decision use "usable".
- **Evidence:** DR2 RD-10 (Maya Shah): "**Damaged:** The existing card may remain usable while replacement is being processed, subject to existing servicing eligibility rules." DR2 RD-11 (Sofia Bennett): "For damaged-card replacement, the existing card can remain active during the normal replacement period unless another servicing condition requires it to be disabled." DR3 RD-17: before confirmation the customer must understand "whether the existing card will remain usable or become unusable as a result of the request". RQG: acceptance criteria "should describe observable outcomes sufficiently clearly that product, engineering and testing can reach the same interpretation." UST: criteria should cover "business-rule boundaries" and "information that must be presented to the customer".
- **Why it matters:** Testers and engineers may read "may/can remain" differently: optional behaviour, or the default with an exception. The pre-submission disclosure for damaged cards depends on the answer. This affects testability and the consistency of AC7 with AC11 and AC12. It does not prevent solution assessment from beginning.
- **Recommended action:** Ask Maya Shah, with servicing input from Sofia Bennett within her authority, whether for a damaged-card replacement the existing card remains usable by default during the normal replacement period, and what the customer should understand before confirming when a servicing condition requires it to be disabled. If the answer only confirms the existing wording, the elaboration workflow can align AC7's terminology ("active" vs "usable") from existing evidence. Exact wording may remain with later UX work (CC Round 3).

### IR-001-C02: The equivalence of "successfully submitted" and "accepted" rests on a statement without a named business decision-maker

- **Category / severity:** Clarification needed / Minor
- **Location:** [feature.md](../requirements/feature.md) BR-04 (fourth bullet); bears on F01-S01-AC8 and AC15
- **Finding:** BR-04 states that "successfully submitted" (RD-10) and "accepted replacement request" (RD-11) "describe the same business boundary". The feature correctly labels this as returned by the Client Delivery Lead, and the client file explicitly keeps that interpretation as returned by the Client Delivery Lead, not as Maya Shah's decision. It defines when the existing card must stop being usable relative to what the customer is told, so it functions as a business-rule boundary. Under RDG, the delivery lead "is not the authority for the change's business rules". Maya Shah's own approved wording uses both terms (RD-10 "once … successfully submitted"; invariant "successful acceptance"), so a conflict is unlikely. Her explicit endorsement of the equivalence is not recorded.
- **Evidence:** DR3 Lost/stolen business-event interpretation: "The interpretation statement and the instruction not to decompose the internal sequence remain as the Client Delivery Lead returned them." "For requirements purposes, Maya Shah's 'successfully submitted' and Sofia Bennett's 'accepted replacement request' describe the same business boundary." RDG — Delivery Lead: "The delivery lead is not the authority for the change's business rules."
- **Why it matters:** AC8 is keyed to "submitted successfully" and AC15 to "successfully accepted". If the two boundaries ever differed, the lost/stolen invariant could be tested inconsistently. The risk is low.
- **Recommended action:** At business review, ask Maya Shah to confirm the equivalence as a business position, or confirm that the existing transparent labelling is sufficient. No change to the requirements is needed unless she says otherwise.

### IR-001-C03: Required Feature ID and client story identifier not assigned

- **Category / severity:** Clarification needed / Minor
- **Location:** [feature.md](../requirements/feature.md) Feature ID; [user-stories.md](../requirements/user-stories.md) F01-S01 Client identifier
- **Finding:** FT lists Feature ID as a required field, "assigned by the work-management system". The feature records "Not yet assigned" and uses the workflow key F01. The story uses workflow key F01-S01. This is transparently recorded, not invented. Client material does not say at what point the identifier must exist or who obtains it.
- **Evidence:** FT: "**Feature ID:** assigned by the work-management system." UST: "Story ID" required.
- **Why it matters:** Traceability currently depends on workflow keys. This is housekeeping, with no effect on solution assessment content.
- **Recommended action:** Clarify whether a work-management identifier is expected before business review or solution assessment, and who obtains it. Client evidence does not establish a role for this. Daniel Mercer coordinates delivery progression (DPT) and is the evident coordination point to ask; that is not an assumption that he holds the responsibility.

### IR-001-F01: Discovery log retains a stale RD-13 blocking rationale that reads as current

- **Category / severity:** Confirmed defect / Minor
- **Location:** [requirements-discovery-log.md](../requirements/requirements-discovery-log.md) Summary row RD-13 (Blocking column) and RD-13 "Blocking" field
- **Finding:** RD-13 is Answered (round 3, decided by Maya Shah). The summary row still reads "Potentially blocking (deciding role not recorded)". The Blocking field still says, unmarked: "However, the business outcome that position relies on was returned without a recorded deciding role … Whether readiness holds without it is unclear until the deciding role is recorded." DR3 RD-13 records the deciding role, so this text is superseded but is not marked as such. Other parts of the same entry are correctly marked superseded.
- **Evidence:** DR3 RD-13: "**Decided by:** Maya Shah, as accountable business owner, approves these as business requirements". DP — Information history: "don't allow superseded guidance to masquerade as current guidance either."
- **Why it matters:** A reader of the log could conclude that RD-13 still carries an authority doubt affecting readiness. Presentation only; the feature and story apply the round-3 decision correctly.
- **Recommended action:** Correction from existing evidence: mark the round-2 rationale superseded in the RD-13 Blocking field and summary row, citing DR3 RD-13 and CC Round 3.

### IR-001-G01: No client-defined review categories, severities, result terms or audience for independent requirements review

- **Category / severity:** Enterprise guidance gap/conflict / Minor
- **Location:** `enterprise-inputs/guidance/`, `standards/`
- **Finding:** Client material defines observation types and audience only for intake review ([intake-review-guidance.md](../../../enterprise-inputs/guidance/intake-review-guidance.md)), and an audience only for the working Requirements Readiness Assessment for this change (CC Round 1). Nothing defines how an independent requirements review should classify findings, what result terms to use, or who the audience is. This review therefore uses the reviewer workflow's fallback terms, stated as non-client policy in §3.
- **Evidence:** Intake Review Guidance: "The normal audience for an intake-readiness assessment is …"; no equivalent for requirements review in any listed file.
- **Why it matters:** The terms in this report may not match how the client wants review results expressed. It does not affect the substance of the review.
- **Recommended action:** If the client wants consistency, the Client Delivery Lead (the role that has confirmed reusable guidance) could state review conventions and audience. No action needed for this change to proceed.

## 5. Domain observations (not client requirements)

These are prompted by general domain knowledge, not by client evidence. They are questions only. They must not become requirements unless the client establishes them in `enterprise-inputs/`.

### IR-001-D01: Customer declines at the review step

- **Observation:** AC11 requires the customer to review and confirm before submission, and the delivery destination is shown so the customer can recognize it. Changing the address is out of scope, and the client said not to define the correction process here (DR3 RD-17). That decision is not reopened. No business outcome is stated for a customer who chooses not to confirm, for example because the destination is wrong.
- **Why it may matter:** It is an alternative path at a point the client deliberately created. Whether "no request is created" or any signposting is expected may affect testing.
- **Question:** When a customer reviews the request and does not confirm it, is any business outcome required (for example, that no replacement request is created and the existing card is unaffected), or is this left entirely to UX?
- **Role to ask:** Maya Shah, accountable business/product owner.

### IR-001-D02: Charges or fees for replacement

- **Observation:** The capability must operate within the existing debit-card products and servicing model (CR constraints, DR1 RD-06). Client evidence does not say whether the existing servicing model applies any charge to replacement in any scenario.
- **Why it may matter:** If a charge applies, it could be information the customer must understand before confirming, which UST lists as an acceptance-criteria area.
- **Question:** Under the existing servicing model, does any replacement scenario in scope involve a charge or other customer-relevant term that the customer must understand before confirming? "None" is a valid answer.
- **Role to ask:** Maya Shah, with existing-rule input from Sofia Bennett within her authority.

### IR-001-D03: Stolen-card customers who also have concerns about account activity

- **Observation:** The client instructed that no speculative fraud constraints be added (DR1 RD-06), and control implications are deferred to control assessment (RD-09). This observation does not propose a constraint. It asks only whether the business intends any customer-facing direction within this journey.
- **Why it may matter:** Customers reporting a stolen card may also need help with activity on the card. Whether that is outside this capability or handled elsewhere affects scope clarity for the stolen scenario.
- **Question:** For the stolen scenario, is any customer-facing direction about other concerns (for example unrecognized transactions) within the scope of this capability, or is it outside scope and left to existing processes and control assessment?
- **Role to ask:** Maya Shah, accountable business/product owner.

## 6. Legitimately deferred items

| ID | Open item | Client material allowing it to remain open | Later activity | Owner / coordination |
|---|---|---|---|---|
| IR-001-L01 | RD-08: additional impacted capabilities, systems and dependencies | RRS Unknowns ("Items legitimately dependent on technical analysis, architecture or control assessment may remain open"); CC Handling of open items; CC Round 4 and DR4 RD-19 | Solution assessment | Daniel Mercer coordinates; architecture representatives confirmed when assessment begins (DR4 RD-19) |
| IR-001-L02 | RD-09: control implications, including possible lost/stolen differences | RRS Unknowns; CC Handling of open items and Control participants; CCM (control-applicability assessments expected) | Control assessment | Control functions determine their own applicability; Daniel Mercer coordinates; control representatives confirmed when assessment begins |
| IR-001-L03 | RD-15: exact assisted channel, wording and presentation when the request cannot be completed digitally | CC Round 3 ("Exact wording, UX presentation, assisted channels and applicable control-specific guidance may remain for later activities"); DR3 RD-13 (business outcomes fixed; changes return to Maya) | Later UX elaboration / appropriate later activity | Maya Shah for business outcomes; Sofia Bennett for servicing input; UX not established; Daniel Mercer coordinates |
| IR-001-L04 | RD-20: business-level next steps in the confirmation identified by later work | DR4 RD-18 (Maya Shah: none need be established before requirements review); CC Round 4 ("RD-18 is sufficiently resolved") | Later servicing or UX work | Maya Shah for any resulting requirement; Sofia Bennett for servicing input; Daniel Mercer coordinates |

Each item is explicit in the feature, the story and the log, and meets the four expectations the Client Delivery Lead set for outstanding items on this change (DR4 RD-19).

## 7. Questions requiring client authority

| ID | Question | Role with authority (holder if established) | Related items | Blocking? |
|---|---|---|---|---|
| IR-001-Q01 | For damaged-card replacement, does the existing card remain usable by default during the normal replacement period, and what should the customer understand before confirming when a servicing condition requires it to be disabled? | Accountable business/product owner (Maya Shah), with servicing input from the SME (Sofia Bennett) | IR-001-C01 | No |
| IR-001-Q02 | Do you confirm, as a business position, that "successfully submitted" and "successful acceptance" of a lost/stolen replacement are the same boundary? | Accountable business/product owner (Maya Shah) | IR-001-C02 | No |
| IR-001-Q03 | Is a work-management Feature ID / story identifier expected before business review or solution assessment, and who obtains it? | Not established in client evidence; Delivery Lead (Daniel Mercer) coordinates delivery progression | IR-001-C03 | No |
| IR-001-Q04 | Is any business outcome required when a customer reviews but does not confirm the request? | Accountable business/product owner (Maya Shah) | IR-001-D01 | No |
| IR-001-Q05 | Does any in-scope replacement scenario involve a charge or other term the customer must understand before confirming? | Accountable business/product owner (Maya Shah), with SME input (Sofia Bennett) | IR-001-D02 | No |
| IR-001-Q06 | For stolen cards, is any customer-facing direction about other concerns within this capability's scope? | Accountable business/product owner (Maya Shah) | IR-001-D03 | No |
| IR-001-Q07 | Does the accountable owner accept that the elaborated requirements represent the intended business capability sufficiently for solution assessment to begin? (Already raised as RD-21; listed for completeness, not a finding.) | Accountable business/product owner (Maya Shah) | RD-21 | Required by RRS before solution assessment; not blocking for business review |
| IR-001-Q08 | Should independent requirements reviews use client-defined categories, result terms and audience? | Client Delivery Lead (confirms reusable guidance) | IR-001-G01 | No |

## 8. Divergences from the working self-check

Recorded after the findings above were fixed. Findings were not changed as a result.

- **§6 Contradictions, Damaged:** The self-check finds the damaged-card disclosure "consistent with BR-04's 'may remain usable …'" and rates "Stories contain acceptance criteria sufficient to establish expected observable behaviour" as Supported. This review finds consistency but questions the testability of the permissive wording (IR-001-C01).
- **§6 Contradictions, Lost/stolen; AD-29:** The self-check treats the Client Delivery Lead's interpretation as confirming that AC8 and AC15 share a boundary. This review accepts the transparent labelling but asks for the accountable owner's confirmation, because the statement has no named business decision-maker (IR-001-C02).
- **§7 Check 1 (Required feature fields): Pass**, noting that the Feature ID awaits the work-management system. This review records the missing identifier as a minor clarification (IR-001-C03).
- **§7 Check 11 (Decisions applied consistently): Pass**, stating that superseded content is moved to history. This review finds stale, unmarked RD-13 blocking text in the discovery log (IR-001-F01).
- **Audience:** The self-check's audience is a client position for that artifact. This review records the audience for review reports as not defined (IR-001-G01).
- Otherwise the self-check's criterion statuses agree with this review. The self-check's business-acceptance status (Not yet supported, RD-21) matches this review.

## 9. Limitations

- The review is of committed state `822b801`, as stated in the prompt. It did not independently run git commands; it relied on the prompt and the environment's git snapshot for the absence of uncommitted changes.
- Round-4 responses were recorded 2026-12-01 but the date the Client Delivery Lead provided them is not stated (DR4). The review relies on them as recorded.
- Client evidence does not say whether the "Client Delivery Lead" and Daniel Mercer (Delivery Lead) are the same person. The review does not infer either way.
- The readiness interpretations in CC rounds 2 to 4 and DR4 RD-19 are recorded for CR-2026-0147 only. They were applied to this change and to nothing else.
- Nothing genuinely new was noticed only after reading the working self-check.
- Domain observations are deliberately limited to three. They are not an exhaustive scenario analysis.
