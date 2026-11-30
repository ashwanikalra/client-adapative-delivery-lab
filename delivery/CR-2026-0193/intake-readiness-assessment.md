# Intake Readiness Assessment: CR-2026-0193

**Request:** Enable customers to manage existing recurring bill-payment instructions through digital banking
**Classification:** Moderate digital-channel enhancement
**Recorded status:** Accepted for requirements elaboration
**Review status:** Complete
**Last updated:** 2026-11-30
**Audience:** Delivery lead, product/business owner, business analyst, intake team (per IRG)

## Sources

Every statement in this assessment rests only on these client inputs:

| Ref | Source (relative link) | Type | Applicability |
|---|---|---|---|
| CR | [intake-record.md](../../enterprise-inputs/changes/CR-2026-0193/intake-record.md) | Intake record, provided by the Client Delivery Lead. Updated after intake, with client authorization, to relabel "Owning business area" as "Requesting area". | The change under review |
| CC | [client-clarifications.md](../../enterprise-inputs/changes/CR-2026-0193/client-clarifications.md) | Change-specific client clarifications, provided by the Client Delivery Lead after reviewing this assessment | The change under review |
| TPL | [change-request-template.md](../../enterprise-inputs/templates/change-request-template.md) | Change / Request Record Standard. Now includes the Client Delivery Lead's terminology clarification for "Requesting area". | Governs the intake record's fields. No applicability restriction stated. |
| IRS | [intake-readiness-standard.md](../../enterprise-inputs/standards/intake-readiness-standard.md) | Intake Readiness Standard | Applies to "an accepted moderate change" moving into requirements elaboration. CR is accepted and classified Moderate. |
| CCM | [initial-change-classification-model.md](../../enterprise-inputs/standards/initial-change-classification-model.md) | Initial Change Classification Model | Governs classification of digital changes |
| IRG | [intake-review-guidance.md](../../enterprise-inputs/guidance/intake-review-guidance.md) | Intake Review Guidance (Client Delivery Lead) | Governs how intake-review observations are treated, and the audience |
| DP | [delivery-principles.md](../../enterprise-inputs/guidance/delivery-principles.md) | Delivery Principles (Client Delivery Lead) | Applies across delivery activities |
| RDG | [requirements-discovery-guidance.md](../../enterprise-inputs/guidance/requirements-discovery-guidance.md) | Requirements Discovery Guidance (Client Delivery Lead) | Used **only** for its role and decision-authority definitions, to direct clarifications to the right role. Not applied as readiness criteria, because it governs requirements discovery, not intake review. |

**Considered but not applied.** Each of these governs requirements elaboration or later activities, not intake readiness:

- [requirements-readiness-standard.md](../../enterprise-inputs/standards/requirements-readiness-standard.md)
- [requirements-quality-guidance.md](../../enterprise-inputs/guidance/requirements-quality-guidance.md)
- [feature-template.md](../../enterprise-inputs/templates/feature-template.md)
- [user-story-template.md](../../enterprise-inputs/templates/user-story-template.md)

The change folder holds CR and CC. No other client evidence exists for this change.

**Evidence labels:**

- **Client evidence:** what the client sources state.
- **Unresolved:** something the client has explicitly recorded as unknown.
- **Domain observation:** a question raised from banking domain knowledge. It is *not* established client fact or a requirement.

---

## 1. Readiness conclusion

**CR-2026-0193 is ready to enter requirements elaboration. There are no outstanding entry conditions.** The open items below are expected to be resolved progressively during elaboration or later activities (IRG, DP). None of them blocks entry.

The IRS defines an overall readiness test with two parts.

> *Do we know enough to begin structured discovery?*

**Yes.** CR states:

- the problem (avoidable assisted servicing for routine changes to recurring bill-payment instructions);
- the expected outcome;
- the capability: "view an existing recurring instruction, make supported changes, and receive confirmation of the submitted change";
- the customer population: eligible personal-banking customers who use recurring bill payments;
- the channel: authenticated digital banking;
- the established exclusions.

Material unknowns are listed explicitly instead of being hidden behind assumptions.

> *Do we have someone accountable for answering what we don't know?*

**Yes.** CR records the business owner as "Priya Nair, Senior Product Manager, Digital Payments". TPL defines the Business owner field as the "Accountable business/product owner".

**Client position.** CR records the intake decision as "Accepted for requirements elaboration". CC records the Client Delivery Lead's readiness position: "CR-2026-0193 is ready to start requirements elaboration with no outstanding entry conditions." **This assessment agrees with both.** No reconciliation is needed.

---

## 2. Readiness criteria (IRS)

> The terminology below is owned by the intake-review workflow for organizing the review. It is not client-defined policy or classification.

Results use the workflow's fallback terms (Met, Met with note, Needs confirmation, Not met), because the client guidance defines no result terms.

| # | Criterion (client wording) | Result | Evidence and notes | Clarifications |
|---|---|---|---|---|
| 1 | Business problem is understandable | Met | CR: "Customers can view scheduled recurring bill payments through digital banking, but management of some existing recurring instructions requires assisted servicing. This creates avoidable customer effort for routine servicing requests." The problem is understandable without a proposed solution. | None |
| 2 | Expected outcome is stated | Met | CR: "Allow eligible personal-banking customers to manage supported changes to existing recurring bill-payment instructions through authenticated digital banking, reducing the need for assisted servicing for those changes." CR also records a success indicator with no target, which TPL allows: "Do not invent a measurable target simply to complete the field." | None |
| 3 | Scope is bounded enough to begin analysis | Met, with note | The capability, population and channel are all stated (see section 1). Which changes count as "supported", and the detailed eligibility, are recorded open items (UR-1, UR-2). The problem statement says "some" existing instructions require assisted servicing. It does not say which management actions are already available digitally. That question falls within UR-1. The IRS states that "detailed requirements are not required at intake." | None |
| 4 | Known exclusions are recorded | Met | CR: "Creation of a new bill payee and one-time bill payments. Changes to recurring transfers between customer accounts are also outside this request. Additional exclusions may be identified during elaboration." | None |
| 5 | Business ownership is clear | Met, with note | CR names "Priya Nair, Senior Product Manager, Digital Payments" in the Business owner field, which TPL defines as the "Accountable business/product owner". CR does not state her availability during elaboration separately, and no evidence suggests she is unavailable. | None |
| 6 | Known dependencies and constraints are recorded | Met | Dependencies: "Existing bill-payment servicing capability and the current recurring-payment processing service. Additional dependencies may emerge during analysis." Constraints: "Changes must continue to use the bank's existing supported bill-payment network and payee arrangements. Other material constraints have not been identified at intake." | None |
| 7 | Material unknowns are visible | Met | CR open items: "Supported modification types, detailed customer eligibility, handling of changes close to a scheduled payment date, customer-facing exception behaviour, and confirmation behaviour require elaboration. No additional assumptions have been established at intake." The success target, the application and integration impact, and the release commitment are also each stated as not yet established. | None |
| 8 | Priority and desired timing are sufficiently understood | Met | Priority: "Medium". Timing: "considered for a digital-banking release in the first half of 2027. No release commitment has been made." Intake decision: "Accepted for requirements elaboration." | None |
| 9 | Initial classification has been completed | Met | CR: "Moderate digital-channel enhancement". See section 3. | None |
| 10 | There is no unresolved intake-level issue that makes requirements work premature | Met | No artifact inconsistency, no unmet entry condition and no enterprise guidance gap was found (section 4). The only standards-based finding (SF-1) is resolved. All open items are progressively resolvable. | None |

---

## 3. Classification check

The recorded classification is **Moderate digital-channel enhancement**. CCM defines it as a "meaningful change to an existing customer-facing capability that requires requirements elaboration and technology assessment and may involve multiple components or existing integrations." The CR content is consistent with that definition:

- the change extends an existing capability, since customers "can view scheduled recurring bill payments through digital banking";
- the record names an existing channel, an existing bill-payment capability and an existing recurring-payment processing service;
- the record states that "detailed application and integration impact has not yet been assessed."

Nothing in CR indicates new major integrations or technology patterns, substantial cross-platform impact, or urgency. Those are the CCM indicators for the Major / complex and Expedited / mandatory classifications.

CR does not record a classification rationale. TPL does not require one.

The CCM application notes apply: "A classification may also change if later analysis reveals materially different impact." For this classification, CCM expects "standard architecture and control-applicability assessments".

---

## 4. Observations

The categories are client-defined (IRG). The ID prefixes are this workflow's.

### Standards-based findings

| ID | Observation | Source | Blocking / progressive | Action and owner | Clarifications |
|---|---|---|---|---|---|
| SF-1 | **Resolved 2026-11-30.** *Original finding:* TPL requires a "Requesting area" field ("Business/product area originating the request"). CR recorded "Owning business area: Payments and Money Movement" and did not say whether the owning area is also the originating area. *Resolution:* CC confirms "Requesting area for CR-2026-0193: Payments and Money Movement". CR now records the field as "Requesting area", and TPL now states that "'Requesting area' and 'Owning business area' mean the same thing". | CR, CC, TPL | Progressive (was). No longer open. | None. The upstream update is recorded in CR and TPL. | None |

All required TPL fields are now present. The fields that TPL makes optional or "where known" are also completed. Where their content is unknown, CR says so explicitly.

### Artifact inconsistencies

None. The following pairs were checked against each other:

- problem vs. outcome vs. scope;
- scope vs. out of scope;
- affected customers vs. outcome (both say "eligible");
- known impacted systems vs. known dependencies, which are complementary and do not conflict;
- constraints vs. scope;
- classification vs. CCM;
- intake decision vs. open items;
- CC readiness position vs. CR intake decision, which agree;
- CC requesting area vs. the CR "Requesting area" field, which agree.

### Known unresolved items

All are recorded as unknown by the client, and all are progressively resolvable (IRG, DP). The accountable owner for the business decisions is Priya Nair (CR, TPL), and RDG gives business-rule and scope authority to the accountable business/product owner.

| ID | Observation | Source | Blocking / progressive | Action and owner | Clarifications |
|---|---|---|---|---|---|
| UR-1 | Supported modification types. This includes which management actions are not yet available digitally. | CR (open items, problem statement) | Progressive. Elaboration. | Accountable business/product owner (Priya Nair) | None |
| UR-2 | Detailed customer eligibility: "Detailed eligibility has not yet been defined." | CR (affected customers, open items) | Progressive. Elaboration. | Accountable business/product owner (Priya Nair) | None |
| UR-3 | Handling of changes close to a scheduled payment date | CR (open items) | Progressive. Elaboration. | Accountable business/product owner (Priya Nair) | None |
| UR-4 | Customer-facing exception behaviour | CR (open items) | Progressive. Elaboration. | Accountable business/product owner (Priya Nair) | None |
| UR-5 | Confirmation behaviour | CR (open items) | Progressive. Elaboration. | Accountable business/product owner (Priya Nair) | None |
| UR-6 | Success target: "A target has not yet been established." | CR (success indicator) | Progressive. Optional at intake (TPL). | Accountable business/product owner (Priya Nair) | None |
| UR-7 | Application and integration impact: "Detailed application and integration impact has not yet been assessed." Additional dependencies "may emerge during analysis". | CR (impacted systems, dependencies) | Progressive. Technology assessment, which CCM expects for this classification. | Technology Representatives (RDG role), not yet assigned for this change | None |
| UR-8 | Additional exclusions "may be identified during elaboration". | CR (out of scope) | Progressive. Elaboration. | Accountable business/product owner (Priya Nair) | None |
| UR-9 | Release timing: "No release commitment has been made." | CR (desired timing) | Progressive. Delivery planning. No action needed for elaboration. | Not defined in client guidance | None |

### Domain observations / clarifications

The observation below comes from banking domain knowledge. **It is not established client fact or a requirement.**

| ID | Observation | Source | Blocking / progressive | Action and owner | Clarifications |
|---|---|---|---|---|---|
| DO-1 | **Withdrawn 2026-11-30; not carried forward from intake.** *Original observation:* Changes to an existing payment instruction can be subject to servicing controls, such as additional verification. Do any of the changes being considered for self-service currently carry such controls? *Client direction (CC):* the question "is reasonable but premature. Supported modification types should first be established during requirements elaboration, after which existing servicing behaviour, business rules and any relevant control implications can be explored in the appropriate activities." | Domain observation, not client fact. Client direction: CC. | Not applicable (withdrawn) | None | [C-01](intake-review-clarifications.md#c-01-servicing-controls-on-candidate-changes) (Withdrawn) |

### Enterprise guidance gaps/conflicts

*Review-process item owned by this workflow.* None. The IRS applies directly to an accepted moderate change, and the classification maps to CCM. IRG defines the observation categories. Only result terms are undefined, and the workflow fallback covers them (section 2). The TPL terminology note added for "Requesting area" is consistent with the rest of TPL and does not conflict with other guidance.

---

## 5. Actions and owners

No intake-review actions are outstanding.

| Action | Owner | When | Tracking |
|---|---|---|---|
| ~~Answer C-01 (DO-1)~~. **Closed 2026-11-30:** C-01 was withdrawn on the Client Delivery Lead's direction (CC). | n/a | n/a | C-01 (Withdrawn) |
| ~~Confirm or align whether "Owning business area" is also the requesting area (SF-1).~~ **Closed 2026-11-30:** recorded in CR ("Requesting area"), CC and TPL. | n/a | n/a | SF-1 (Resolved) |

No upstream client-artifact updates are recommended.

---

## 6. Carried forward

- **Entry conditions:** none outstanding. No client standard, guidance or decision makes any item here an entry condition for elaboration.
- **Open items for elaboration:** UR-1 to UR-5 and UR-8, with the accountable business/product owner.
- **Open clarifications:** none.
- **Not carried forward:** DO-1 / C-01, on the Client Delivery Lead's direction (CC). CC states that supported modification types should first be established during requirements elaboration. After that, "existing servicing behaviour, business rules and any relevant control implications can be explored in the appropriate activities."
- **Later activities:** UR-7 goes to technology assessment, and UR-9 to delivery planning. For this classification CCM expects "standard architecture and control-applicability assessments", and the classification may be revisited "if later analysis reveals materially different impact".
- **Role assignments:** RDG states that "the people assigned to each role are recorded per change, under `enterprise-inputs/changes/<CR-id>/`". No role assignments are recorded for CR-2026-0193 apart from the business owner in CR. This does not affect intake readiness. The Business Analyst, Delivery Lead, SMEs, UX and Technology Representatives remain unassigned, and are recorded only when the client establishes them.

---

## 7. Assessment history

| Date | Change | Cause |
|---|---|---|
| 2026-11-30 | Initial assessment. Status Complete. Conclusion: ready to enter requirements elaboration, with no outstanding entry conditions. One non-blocking clarification open (C-01). SF-1 open, with an optional intake-record update recommended. | Initial review of CR |
| 2026-11-30 | Resumed after client clarification. Status and conclusion unchanged. The client readiness position is now recorded and agrees with this assessment. **Superseded:** "CR contains no other readiness position". C-01 and DO-1 withdrawn and not carried forward. **Superseded:** C-01 "Open", carried forward as a non-blocking clarification. SF-1 resolved. **Superseded:** SF-1 open, with the intake-record update "not yet recorded". Criterion 10 evidence note updated. No criterion result changed. | CC; the CR "Requesting area" update; the TPL terminology note |
