# Solution Readiness Self-Check (Working): CR-2026-0147

> Working self-check by the target-state-solution-design workflow. Not architecture approval, not a
> control conclusion, not design-owner endorsement and not an independent review. Approval rests
> with the review authority named in the client material.

**Readiness outcome (working):** Not ready for architecture review
**Workflow status:** Clarifications raised: awaiting evidence (SOI-01, SOI-02, SOI-03, SOI-04)
**Last updated:** 2026-12-03

> The labels, statuses, dispositions and readiness terms below are owned by the target-state-solution-design workflow. They are not client-defined policy or terminology.

The client defines no terminology for a pre-review readiness self-check. Its [Solution Readiness / Exit Criteria Standard](../../../enterprise-inputs/standards/solution-readiness-standard.md) states what is expected "before architecture approval", and this self-check assesses the provisional design against those expectations. Keys are workflow keys from [solution-design.md](solution-design.md) and [solution-open-items.md](solution-open-items.md), not client identifiers.

## 1. Basis

**Applied** (each states applicability to Moderate digital-channel enhancements; the Client Delivery Lead confirms the reusable Solution Assessment & Design material applies to CR-2026-0147 in [solution-assessment-start.md](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-start.md)):

- [solution-readiness-standard.md](../../../enterprise-inputs/standards/solution-readiness-standard.md) (REF-16): assessed in §2, in its own areas and wording.
- [solution-design-standard.md](../../../enterprise-inputs/standards/solution-design-standard.md) (REF-15): assessed in §3.
- [solution-design-template.md](../../../enterprise-inputs/templates/solution-design-template.md) (REF-14): section and supporting-output completeness (§6 check 10).
- [solution-assessment-participants-guidance.md](../../../enterprise-inputs/guidance/solution-assessment-participants-guidance.md) (REF-18): decision authority, escalation, control conclusions and the review route.
- [solution-assessment-entry-standard.md](../../../enterprise-inputs/standards/solution-assessment-entry-standard.md) (REF-17): entry confirmed by the Client Delivery Lead; not re-assessed here.
- [delivery-principles.md](../../../enterprise-inputs/guidance/delivery-principles.md) (REF-19): progressive resolution and information history.
- Change-specific: required diagram minimum and identifier position ([solution-assessment-start.md](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-start.md)); role holders ([solution-assessment-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-participants.md)).

**Considered but not applied:**
- Intake and requirements-stage templates, standards and guidance: they govern earlier activities, and the package is accepted.
- [initial-change-classification-model.md](../../../enterprise-inputs/standards/initial-change-classification-model.md): context only.
- `enterprise-inputs/changes/CR-2026-0193/`: a different change.

## 2. Readiness standard assessment

| Area | Expectation | Working status | Evidence (design section, AD, REF) | Open items |
|---|---|---|---|---|
| Business alignment | Solution demonstrably addresses the accepted requirements | Supported with conditions | Design §5: TR-01 to TR-10 cover F01-S01, every current AC and BR-01 to BR-05. TR-03, TR-05 and TR-08 depend on open items | SOI-02, SOI-03 |
| Business alignment | No material requirement has been silently changed | Supported | Design §3, §4; tensions recorded as XA-02, XA-03, XA-04, not resolved in the design | — |
| Business alignment | Material design-driven business decisions have been resolved through the appropriate business authority | **Not supported** | The lost/stolen non-Accepted treatment (CSG-005) arises from technical evidence (REF-13 §2, §4) and is not addressed by the requirements. Maya Shah's decision is not recorded. AD-05 cannot be finalized | SOI-03 |
| Architecture | Impacted systems and major responsibilities are understood | Supported with conditions | Design §7.3, §9. CMP-04's impact is conditional on SOI-01; CMP-07 is Unresolved pending SOI-04; CMP-08 ownership is not established (CSG-003, later activity) | SOI-01, SOI-04 |
| Architecture | Significant integrations and data flows are understood | Partly supported | Design §10, §11. Not yet understood: the servicing context the replacement operations need and whether it includes the address; whether replacement outcomes return in-session; the path to the maintained address | SOI-01, SOI-05 |
| Architecture | Material architecture decisions have been made | Partly supported | AD-01 to AD-07 are proposed with recommended directions. AD-01, AD-04 and AD-05 cannot be finalized until SOI-01 to SOI-03 are answered. No design-owner position is recorded for any AD | SOI-01, SOI-02, SOI-03 |
| Architecture | Relevant alternatives have been considered | Supported | Design §18: genuine alternatives for every AD; options ruled out by evidence (AD-01/B, AD-07/C) are identified as such | — |
| Architecture | Applicable enterprise architecture constraints are satisfied or exceptions are explicitly being handled | Supported with conditions | CON-01 to CON-09 and SCON-01 to SCON-03 are respected (design §17). No exception is identified. The enterprise standards behind SCON-01 are not supplied, and the authority for approving new consumer access is not established | SOI-07 |
| Feasibility | No known technical issue making the solution fundamentally infeasible | Supported with conditions | The designated representative states that digital consumption requires "enhancement or adaptation" of the existing interface (REF-13 §1), which indicates an adaptation path. Whether this holds without platform change is tested by SOI-01 | SOI-01 |
| Feasibility | Important dependencies are identified | Supported | Design §16 | — |
| Feasibility | Material assumptions that could invalidate the architecture are validated or treated as approval conditions/open risks | Supported with conditions | SASM-01 does not invalidate the architecture; if false, a duplicate-protection mechanism is added. Listed for validation | SASM-01 |
| Controls | Material security/privacy/control considerations are sufficiently identified to determine required follow-up | Supported | Design §12, §14: considerations and the functions to assess them, named as REF-13 names them | SOI-04 |
| Controls | No known control issue already invalidates the proposed design | Supported | Preliminary positions are accommodated by AD-06; nothing in REF-13 indicates an invalidating issue | — |
| Controls | Unresolved control matters remain explicit | Supported | SOI-04; design §14 | SOI-04 |
| Operational viability | Major support, failure handling, resilience and operational implications are understood sufficiently to establish that the design can operate | Partly supported | Failure handling for technical failures and restrictions is defined (AD-04). Not established: whether lost/stolen partial failures from the digital journey reach operational follow-up. No support procedure or NFR targets exist yet; these may remain for later activity | SOI-02, SOI-06 |
| Open items | No unresolved item could reasonably cause a fundamentally different architecture | Supported | No gap is dispositioned *Could invalidate* (design §6.1). Each open item's plausible outcomes change the scope of change within the proposed structure (CMP-04 change, AD-04/B, AD-05/B or C, TIF-02). AD-04/B is the largest such change: it adds a status and notification path but keeps the same components and integration path | SOI-01 to SOI-07 |

## 3. Design standard assessment

| Expectation | Working status | Evidence | Open items |
|---|---|---|---|
| Distinguish current-state facts, accepted requirements, assumptions, proposed decisions and unresolved questions | Supported | Statement labels throughout the design; facts cite REF-12 and REF-13 only within their recorded authority | — |
| Do not convert an assumption into a current-state fact | Supported | One assumption (SASM-01), with its basis and the limits of the evidence stated | SASM-01 |
| Requirements remain authoritative; no silent rewrite; business changes return to the business owner | Supported | XA-02 to XA-04; SOI-03 directed to Maya Shah | SOI-03 |
| Existing systems described from authoritative information or accountable people | Supported | Design §6 cites REF-12 and REF-13 with named confirmations; current-state working artifacts are cited as context only | — |
| Material assumptions record assumption, necessity, impact if false and validator | Supported | Design §17.2 | — |
| Material choices document decision, viable alternatives, trade-offs, selected direction, rationale; genuine, not retrospective | Supported | Design §18, §19; alternatives were assessed against DRV-01 to DRV-09 | — |
| Unknowns remain visible; an open item may progress beyond architecture only if it does not invalidate the architecture and has a later owner or activity | Supported | SOI register; §5 of the open-items file names a later activity for each carried item | — |
| Level of detail sufficient to judge feasibility and coherence, without class-level, field-level or schema detail | Supported | No fields, schemas, error codes or test cases. Outcome categories are named only because AD-04 depends on them | — |

## 4. Additional dimensions

All covered in §2–§3: business alignment, coherence (§2 Architecture), component responsibilities, integrations and data flows, feasibility, assumptions, security/privacy/control, operational viability, traceability (§2 first row), unresolved decisions, and readiness for review (§5).

## 5. Outcome

**Not ready for architecture review** (working view). Reasons:

1. **Unresolved material design-driven business decision.** What the customer is told about the existing card when a lost/stolen request is not accepted (CSG-005) is a business decision that is not recorded. The readiness standard requires such decisions to be resolved through the business authority before approval. → SOI-03, Maya Shah.
2. **Material decisions cannot be finalized.** AD-01 and AD-04 depend on the servicing context the operations assume and on whether outcomes return in-session. → SOI-01.
3. **Operational viability not yet established** for lost/stolen partial failures originating digitally. AD-05 depends on this. → SOI-02.

No item is judged able to force a fundamentally different architecture. Once SOI-01 to SOI-03 are answered, the expected outcome is *Ready for architecture review with stated conditions*. The following could legitimately remain as conditions or open risks:
- SOI-04, as an explicit control matter under the Controls area;
- SOI-05, if settled before approval;
- SOI-06, under detailed operational procedures and monitoring;
- SOI-07, for the review to determine;
- SASM-01;
- the later-activity items.

This is a working view. Architecture approval rests with the designated architecture reviewer or review group through Digital Architecture Review ([solution-assessment-participants-guidance.md](../../../enterprise-inputs/guidance/solution-assessment-participants-guidance.md#architecture-approval)). The design owner cannot self-approve.

## 6. Consistency checks

| # | Check | Result |
|---|---|---|
| 1 | Every `[Fact]` cites a registered client source within its recorded authority and scope | Pass. Facts cite REF-09, REF-10, REF-12 and REF-13. Statements REF-13 attributes only to section participants are cited without naming an individual. Control positions are labelled preliminary |
| 2 | No requirement restated more strongly, narrowly or broadly; tensions are XA items | Pass. Requirements are referenced by key; XA-02 to XA-04 record the tensions |
| 3 | Assumptions and constraints separate; assumption fields complete; none stands in for a gap or business decision | Pass. Address-in-servicing-context and in-session outcomes were kept as open items (SOI-01), not made into assumptions |
| 4 | Every material choice has an AD with genuine alternatives | Pass. Operational logging and support were judged single-option and stated in §15 without an AD |
| 5 | No decision worded or statused as decided or approved without evidence; escalation authorities named | Pass. All ADs Proposed; no *Escalation required* status, since the evidence establishes no exception. SOI-07 records that the consumer-access approval authority is unknown |
| 6 | Every current-state gap has one design disposition; differences from the triage explained | Pass. Eleven gaps dispositioned (design §6.1); the CS-02 difference is explained and raised as XA-01 |
| 7 | Every component and interface is a current-state key or TCMP/TIF, with one impact | Pass. CMP-01 to CMP-08; IF-01 to IF-03 and IF-05 to IF-08; TIF-01, TIF-02; no TCMP |
| 8 | Diagrams agree with the design; established, proposed and conditional are distinct | Defect fixed. A TIF-01 response in the J1 interaction diagram was prefixed "Existing data:", which is not a contract prefix and implied an established interaction; corrected to "Conditional SOI-05:". The IF-06 source appears as an unresolved node mapped to its evidence wording, because the calling component is not established |
| 9 | Every story traced; no requirement shown as covered while its open item remains | Pass. F01-S01 traced; TR-02 to TR-09 carry their open items |
| 10 | Every required and conditionally required template section and supporting output present | Pass. Sections 1 to 23 present. Diagrams, component/dependency inventory (§9), interface inventory (§10), decision records (§19; AD-01 an ADR candidate, not created) and traceability (§5) are present |
| 11 | No person, role assignment, reviewer, owner, date or external identifier without client evidence | Pass. Aisha Rahman, Maya Shah, Daniel Mercer, Owen Clarke, Victor Chen and Sofia Bennett are named per REF-10 and REF-11. Laura Tremblay and Nina Patel are named only as evidence-pack leads. No reviewer named. No external IDs |
| 12 | Detail at the level the design standard sets | Pass |
| 13 | Every SOI, XA, RSK and gap referenced exists in its home, and vice versa | Pass. SOI-01 to SOI-07, XA-01 to XA-05, RSK-01 to RSK-07, CS-01 to CS-06, CSG-001 to CSG-005 |
| 14 | Every owned artifact states provisional status and non-approval | Pass |

## 7. History

- 2026-12-03: Created (New pass). Outcome: Not ready for architecture review. Workflow status: Clarifications raised: awaiting evidence (SOI-01 to SOI-04).
