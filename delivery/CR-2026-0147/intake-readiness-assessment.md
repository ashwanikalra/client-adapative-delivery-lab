# Intake Readiness Assessment: CR-2026-0147

**Request:** Enable customers to request replacement of an existing debit card through digital banking
**Assessment date:** 2026-11-29
**Recorded classification:** Moderate digital-channel enhancement
**Recorded status:** Accepted for requirements elaboration
**Audience:** Delivery lead, product/business owner, business analyst, intake team

## Sources

Every statement in this assessment is based only on these client inputs:

| Ref | Source | Type |
|---|---|---|
| CR | [CR-2026-0147-intake.md](../../enterprise-inputs/CR-2026-0147-intake.md) | Intake record |
| TPL | [change-request-template.md](../../enterprise-inputs/templates/change-request-template.md) | Change / Request Record Standard |
| IRS | [intake-readiness-standard.md](../../enterprise-inputs/standards/intake-readiness-standard.md) | Intake Readiness Standard |
| CCM | [initial-change-classification-model.md](../../enterprise-inputs/standards/initial-change-classification-model.md) | Initial Change Classification Model |
| IRG | [intake-review-guidance.md](../../enterprise-inputs/guidance/intake-review-guidance.md) | Intake Review Guidance |
| DP | [delivery-principles.md](../../enterprise-inputs/guidance/delivery-principles.md) | Delivery Principles |

The labels below show what each statement rests on:

- **Client evidence:** what the client sources state.
- **Unresolved:** something the client has explicitly marked as unknown.
- **Domain observation:** a question raised from banking domain knowledge. It is *not* established client fact or a requirement.

---

## 1. Readiness decision

**CR-2026-0147 is ready for requirements elaboration, subject to confirmation of the accountable business/product owner before elaboration begins.**

This matches the Client Delivery Lead's current position (IRG).

The IRS readiness test asks two questions:

> *Do we know enough to begin structured discovery?*

**Yes.** The problem, expected outcome, capability, customer population and channel are all stated. The established exclusions are recorded, and the material unknowns are listed explicitly instead of being hidden behind assumptions.

> *Do we have someone accountable for answering what we don't know?*

**Not yet established.** The intake record identifies the owning function, Everyday Banking Product. It does not establish an accountable person who is available to resolve decisions during elaboration (see criterion 5 and question Q1).

Apart from criterion 5, and criterion 10 which depends on it, no observation in this assessment blocks entry into elaboration.

---

## 2. Readiness criteria (IRS)

| # | Criterion | Result | Evidence and notes |
|---|---|---|---|
| 1 | Business problem is understandable | Met | CR: customers "currently have limited self-service options and may need to contact the bank or visit a branch." The problem is understandable without a proposed solution. It is stated qualitatively, which the IRS allows. |
| 2 | Expected outcome is stated | Met | CR: "Allow more customers to complete an eligible debit-card replacement request through digital banking without requiring assisted servicing." |
| 3 | Scope bounded enough to begin analysis | Met | Capability: replacement of existing debit cards. Population: existing personal-banking customers. Channel: authenticated digital banking. What counts as "eligible" or "appropriate" is **unresolved** (CR open items), which is expected at intake. |
| 4 | Known exclusions recorded | Met | CR: new-card applications and credit-card replacement are out of scope. "Other exclusions have not yet been determined" is **unresolved** and correctly left unknown. |
| 5 | Business ownership is clear | **Needs confirmation, potentially blocking** | CR records the business owner as "Everyday Banking Product". This establishes the owning function. It does not establish an accountable business/product owner available to resolve decisions during elaboration. Confirm before elaboration begins (Q1). |
| 6 | Known dependencies and constraints recorded | Met, with note | Dependency: "Existing debit-card servicing capability." Additional dependencies are **unresolved**. Constraints: the CR says "To be validated during requirements elaboration." Whether any material assumptions or constraints exist has not yet been established (see Q4). |
| 7 | Material unknowns are visible | Met | CR open items: eligibility, supported replacement scenarios, customer journey, exception handling and detailed servicing behaviour have "not yet been defined." |
| 8 | Priority and desired timing sufficiently understood | Met | Priority: Medium. Timing: "Targeted for a future digital-banking release," with no committed date. The product area has accepted the work (CR status). |
| 9 | Initial classification completed | Met | "Moderate digital-channel enhancement" (CR), which is consistent with the CCM. See section 3. |
| 10 | No unresolved intake-level issue makes requirements work premature | **Needs confirmation** | Depends on criterion 5: the available evidence does not yet establish the accountable individual. No other intake-level issue has been identified that would make requirements elaboration premature. This is not a separate problem. Once the accountable owner is confirmed, criteria 5 and 10 can both become Met. |

---

## 3. Classification check

**Client evidence:** The CCM defines a Moderate digital-channel enhancement as a "meaningful change to an existing customer-facing capability that requires requirements elaboration and technology assessment and may involve multiple components or existing integrations." The client's own rationale for CR-2026-0147 is that it "changes an existing authenticated customer-facing banking capability and is expected to require technology and control assessment, while nothing currently known indicates a major transformation" (CCM).

The CR content matches that definition, and this review found no basis for a different classification. Under the CCM, "standard architecture and control-applicability assessments are expected" for this classification.

Revisit the classification if elaboration or subsequent assessment reveals materially broader impact than was known at intake.

---

## 4. Observations

### 4.1 Standards-based findings

These are places where the intake record does not fully match the Change / Request Record Standard (TPL). **None blocks entry into elaboration.**

| ID | Finding | Standard | Impact | Required action |
|---|---|---|---|---|
| SF-1 | **Business rationale** is not recorded. | TPL: required. "Why the organization should make the change." | Not blocking. The missing rationale does not prevent requirements discovery from beginning. | The requestor or business owner supplies the business rationale, and the intake record is updated. Downstream elaboration work should not substitute for correcting the intake record (DP, Q2). |
| SF-2 | **Date raised** is not present in the record. | TPL: required, system-captured. | Not blocking. It may exist in the intake system and simply be missing from this record. | Intake team to confirm from the system of record. |
| SF-3 | **Intake decision** is not recorded as a field. "Current status: Accepted for requirements elaboration" conveys the decision. | TPL: required. "Accepted, deferred, rejected, or returned for additional information." | Not blocking. The decision is clear from the status. | Intake team may want to record it in the standard field. |

### 4.2 Artifact inconsistencies

**None identified.** Checks made:

- Requestor (Digital Banking Product) and owning business area (Everyday Banking) are different parties, which the template permits.
- The recorded classification is consistent with the CCM and the client's stated rationale.
- The recorded status ("Accepted for requirements elaboration") is consistent with the Client Delivery Lead's current conditional readiness position (IRG).
- The stated scope, exclusions, customer population and channel do not contradict each other.

### 4.3 Known unresolved items

The client has explicitly identified these as unknown. These items remain open as the change enters elaboration. They should be resolved or progressively refined in the appropriate subsequent delivery activities (DP).

UR-1 to UR-5 begin to be explored during requirements elaboration. Impacted systems (UR-7), technical dependencies (UR-8) and control implications may only become fully understood during solution or control assessment, and should not be forced to closure during requirements elaboration (IRG).

| ID | Unresolved item | Source |
|---|---|---|
| UR-1 | Eligibility rules | CR open items |
| UR-2 | Supported replacement scenarios | CR open items |
| UR-3 | Customer journey | CR open items |
| UR-4 | Exception handling | CR open items |
| UR-5 | Detailed servicing behaviour | CR open items |
| UR-6 | Exclusions beyond new-card applications and credit cards | CR out of scope |
| UR-7 | Additional impacted capabilities or systems | CR known affected capability |
| UR-8 | Additional dependencies | CR known dependencies |
| UR-9 | Whether any material assumptions or constraints exist has not yet been established | CR known assumptions / constraints |

### 4.4 Domain observations

> These come from general banking domain knowledge. **The client has not established them, and they are not requirements.** They are raised only to sharpen clarification questions.

| ID | Observation | Relates to | Question |
|---|---|---|---|
| DO-1 | Debit-card replacement can involve different scenarios, such as damaged, lost or stolen cards, which may have materially different servicing and control implications. The client has not yet established which scenarios are in scope. | UR-2 | Q3 |

---

## 5. Clarification questions

Q1 is an entry condition and must be answered **before elaboration begins**. The other questions do not block entry. They are resolved or progressively refined during elaboration or the appropriate subsequent delivery activity (IRG).

| # | Question | Directed to | Relates to |
|---|---|---|---|
| Q1 | Who is the accountable business/product owner who will resolve requirements and scope questions during elaboration? | See action below | Criteria 5 and 10 |
| Q2 | What is the business rationale for this change? Please supply it so the intake record can be updated. | Requestor / Business owner | SF-1 |
| Q3 | Which debit-card replacement scenarios (for example damaged, lost or stolen) are intended to be in scope? *(Domain observation; not client fact.)* | Business owner | UR-2, DO-1 |
| Q4 | Are any material constraints already known for this change? *(For meaning only: a constraint might be, for example, a policy, regulatory or operational constraint. These examples are non-exhaustive and do not imply that any such constraint exists for this change.)* | Business owner / Intake team | Criterion 6, UR-9 |

**Q1 action**

- **Action owner:** Everyday Banking Product. The owning product function is accountable for providing the named owner.
- **Coordination:** Intake team. The intake team or delivery lead may coordinate or verify the action. The delivery lead is not accountable for supplying business ownership.
- **Required before:** requirements elaboration begins.

---

## 6. Carried forward from intake

- **Before elaboration begins:** Everyday Banking Product confirms the accountable business/product owner (criteria 5 and 10, Q1)
- Unresolved items UR-1 to UR-9
- Clarification questions Q2 to Q4
- Template findings SF-1 to SF-3. SF-1 needs the intake record itself to be updated.
- Standard architecture and control-applicability assessments expected for a Moderate classification (CCM)
- Revisit the classification if elaboration or subsequent assessment reveals materially broader impact than was known at intake
