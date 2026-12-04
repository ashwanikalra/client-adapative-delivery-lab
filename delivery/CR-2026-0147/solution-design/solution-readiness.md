# Solution Readiness Self-Check (Working): CR-2026-0147

> Working self-check by the target-state-solution-design workflow. Not architecture approval, not a
> control conclusion, not design-owner endorsement and not an independent review. Approval rests
> with the review authority named in the client material.

**Readiness outcome (working):** Ready for architecture review with stated conditions
**Workflow status:** Revision completed: stopping for user review
**Last updated:** 2026-12-04

> The labels, statuses, dispositions and readiness terms below are owned by the target-state-solution-design workflow. They are not client-defined policy or terminology.

The client defines no terminology for a pre-review readiness self-check. Its [Solution Readiness / Exit Criteria Standard](../../../enterprise-inputs/standards/solution-readiness-standard.md) states what is expected "before architecture approval", and this self-check assesses the provisional design against those expectations. Keys are workflow keys from [solution-design.md](solution-design.md) and [solution-open-items.md](solution-open-items.md), not client identifiers.

## 1. Basis

**Applied** (each states applicability to Moderate digital-channel enhancements; the Client Delivery Lead confirms the reusable Solution Assessment & Design material applies to CR-2026-0147 in [solution-assessment-start.md](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-start.md)). Unchanged since 2026-12-03:

- [solution-readiness-standard.md](../../../enterprise-inputs/standards/solution-readiness-standard.md) (REF-16): assessed in §2, in its own areas and wording.
- [solution-design-standard.md](../../../enterprise-inputs/standards/solution-design-standard.md) (REF-15): assessed in §3.
- [solution-design-template.md](../../../enterprise-inputs/templates/solution-design-template.md) (REF-14): section and supporting-output completeness (§6 check 10).
- [solution-assessment-participants-guidance.md](../../../enterprise-inputs/guidance/solution-assessment-participants-guidance.md) (REF-18): decision authority, escalation, control conclusions and the review route.
- [solution-assessment-entry-standard.md](../../../enterprise-inputs/standards/solution-assessment-entry-standard.md) (REF-17): entry confirmed by the Client Delivery Lead; not re-assessed here.
- [delivery-principles.md](../../../enterprise-inputs/guidance/delivery-principles.md) (REF-19): progressive resolution and information history.
- Change-specific:
  - required diagram minimum and identifier position ([solution-assessment-start.md](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-start.md));
  - role holders ([solution-assessment-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-participants.md));
  - the control representatives' expectations "before architecture approval" and the conditional-verification route ([solution-design-clarification.md — SOI-04](../../../enterprise-inputs/changes/CR-2026-0147/solution-design-clarification.md#soi-04-authentication-and-controls), REF-32).

**Considered but not applied:**
- Intake and requirements-stage templates, standards and guidance: they govern earlier activities, and the package is accepted.
- [initial-change-classification-model.md](../../../enterprise-inputs/standards/initial-change-classification-model.md): context only.
- `enterprise-inputs/changes/CR-2026-0193/`: a different change.
- The Client Delivery Lead's statement that Aisha Rahman "has enough information to perform the one planned revision" (REF-32). It is a delivery-progression position, not a readiness test, and is not used as evidence for any row below.

## 2. Readiness standard assessment

| Area | Expectation | Working status | Evidence (design section, AD, REF) | Open items |
|---|---|---|---|---|
| Business alignment | Solution demonstrably addresses the accepted requirements | Supported with conditions | Design §5: TR-01 to TR-11 cover F01-S01, every current AC including AC16 and AC17, and BR-01 to BR-05. TR-03 and TR-05 depend on SOI-08, TR-08 on SOI-10 and TR-11 on SOI-11. Each has a requirement-compliant fallback | SOI-08, SOI-10, SOI-11 |
| Business alignment | No material requirement has been silently changed | Supported | Design §3, §4. Tensions recorded as XA-02 and XA-04, not resolved in the design. XA-03 resolved through the business owner (REF-09) | — |
| Business alignment | Material design-driven business decisions have been resolved through the appropriate business authority | Supported | The lost/stolen partial-failure treatment was decided by Maya Shah (REF-32 SOI-03) and accepted as AC16 and AC17 (REF-09, REF-33). No other design-driven business decision is pending. XA-02 goes to Maya Shah only if SOI-08 is answered "no" | — |
| Architecture | Impacted systems and major responsibilities are understood | Supported with conditions | Design §7.3, §9. CMP-04 Reused unchanged on REF-32. Card Servicing Operations is identified as the referral target. CMP-07 is Unresolved pending formal control assessment. CMP-08 ownership is not established (CSG-003, later activity) | SOI-04 |
| Architecture | Significant integrations and data flows are understood | Partly supported | Design §10, §11. Now understood: the required servicing context, in-session outcomes, the outcome categories available to a digital consumer, the partial-failure behaviour and the referral target (REF-32). Not yet understood: the Digital Banking path to the maintained address (SOI-05), and the exception-referral mechanism (SOI-10). Neither changes the architecture's shape. SOI-05 should be settled before approval; SOI-10 sits within the "detailed operational procedures" the standard allows to remain | SOI-05, SOI-10 |
| Architecture | Material architecture decisions have been made | Supported with conditions | AD-01 to AD-07 each have a recommended direction, with no outstanding condition that could change it except AD-06 enablement per scenario. All remain Proposed. Aisha Rahman's position as design owner is not recorded for any of them | SOI-04 |
| Architecture | Relevant alternatives have been considered | Supported | Design §18: genuine alternatives for every AD. Options ruled out or made unnecessary by evidence are identified as such (AD-01/B, AD-04/B, AD-06/A, AD-07/C) | — |
| Architecture | Applicable enterprise architecture constraints are satisfied or exceptions are explicitly being handled | Supported with conditions | CON-01 to CON-09 and SCON-01 to SCON-05 are respected (design §17). No exception is identified. The enterprise standards behind SCON-01 are not supplied, and the authority for approving new consumer access is not established | SOI-07 |
| Feasibility | No known technical issue making the proposed solution fundamentally infeasible | Supported | The designated representatives confirm "technical reuse feasibility": no new core replacement capability, and reuse through the existing interface subject to contract and authorization changes (REF-32). The client qualifies this as not approval of a target design, and this self-check treats it only as evidence of feasibility | — |
| Feasibility | Important dependencies are identified | Supported | Design §16, including Card Servicing Operations and the SOI-09 agreement | — |
| Feasibility | Material assumptions that could invalidate the architecture are validated or treated as approval conditions/open risks | Supported with conditions | SASM-01 does not invalidate the architecture; if false, a duplicate-protection mechanism is added. Listed for validation; REF-32 does not address it | SASM-01 |
| Controls | Material security/privacy/control considerations are sufficiently identified to determine required follow-up | Supported | Design §12, §14. The five formal determinations REF-32 lists are mapped to the design, and the functions are named as the evidence names them | SOI-04 |
| Controls | No known control issue already invalidates the proposed design | Supported | Preliminary guidance: no established control "inherently prohibits" the approach (REF-32). This is "not equivalent to approving the proposed architecture", and the self-check uses it only as the absence of a known invalidating issue | — |
| Controls | Unresolved control matters remain explicit | Supported | SOI-04, SOI-09; design §14; SCON-05 for before implementation | SOI-04, SOI-09 |
| Operational viability | Major support, failure handling, resilience and operational implications are understood sufficiently to establish that the design can operate | Supported with conditions | Failure handling is defined at architecture level: no confirmation without Accepted (AD-04), lost/stolen status read and referral to the existing follow-up path (AD-05), and timeouts treated as technical failures (§13). The referral mechanism (SOI-10), support procedure and NFR targets (SOI-06) remain, as detailed operational procedures and monitoring configuration the standard allows | SOI-06, SOI-10 |
| Open items | No unresolved item could reasonably cause a fundamentally different architecture | Supported with conditions | No gap is dispositioned *Could invalidate* (design §6.1). Every other open item has a fallback within the proposed structure. CS-05 is the one item the current-state triage rates "Unclear" on this test. The design's reasoning that it does not threaten the architecture's shape is in §6.1. The client's route for carrying the verification requirement into review is an agreement by the reviewers and control functions, which "has not yet been granted" (REF-32) | SOI-04, SOI-09 |

## 3. Design standard assessment

| Expectation | Working status | Evidence | Open items |
|---|---|---|---|
| Distinguish current-state facts, accepted requirements, assumptions, proposed decisions and unresolved questions | Supported | Statement labels throughout the design. Facts cite REF-12, REF-13 and REF-32 within their recorded authority, with collective attributions and out-of-scope statements qualified | — |
| Do not convert an assumption into a current-state fact | Supported | One assumption (SASM-01), with its basis and the limits of the evidence stated. REF-32's reuse statement is used as fact only with its "not approval" qualifier | SASM-01 |
| Requirements remain authoritative; no silent rewrite; business changes return to the business owner | Supported | The SOI-03 outcome returned to Maya Shah and entered the package through the requirements workflow (REF-09). XA-02 and XA-04 kept | — |
| Existing systems described from authoritative information or accountable people | Supported | Design §6 cites REF-12, REF-13 and REF-32 with named confirmations. Current-state working artifacts are cited as context only | — |
| Material assumptions record assumption, necessity, impact if false and validator | Supported | Design §17.2 | — |
| Material choices document decision, viable alternatives, trade-offs, selected direction, rationale; genuine, not retrospective | Supported | Design §18, §19. Alternatives were reassessed against DRV-01 to DRV-10. AD-05's change of direction is recorded with its cause, and the previous direction is quoted in History | — |
| Unknowns remain visible; an open item may progress beyond architecture only if it does not invalidate the architecture and has a later owner or activity | Supported | SOI register. §5 of the open-items file names a later activity for each carried item | — |
| Level of detail sufficient to judge feasibility and coherence, without class-level, field-level or schema detail | Supported | No fields, schemas, error codes or test cases. The servicing-context elements and outcome categories are named as REF-32 names them, because AD-01, AD-04 and AD-05 depend on them | — |

## 4. Additional dimensions

All covered in §2–§3: business alignment, coherence (§2 Architecture), component responsibilities, integrations and data flows, feasibility, assumptions, security/privacy/control, operational viability, traceability (§2 first row), unresolved decisions, and readiness for review (§5).

## 5. Outcome

**Ready for architecture review with stated conditions** (working view).

No expectation is Not supported. No design-driven business decision is unresolved. No known issue makes the design infeasible. No open item is judged able to force a fundamentally different architecture, subject to condition 1.

Conditions:

1. **Conditional verification agreement (SOI-09).** The design goes to review with the exact verification requirement still conditional. Under REF-32 this is acceptable only if the architecture reviewers and relevant control functions agree that its eventual determination will not require fundamental redesign. That agreement has not been granted. If it is refused, this outcome becomes *Not ready for architecture review* until formal control determination (SOI-04) is available.
2. **Formal control assessment (SOI-04)** remains an explicit control matter. Its determinations must be incorporated before the affected functionality is implemented or enabled (SCON-05).
3. **Maintained-address path (SOI-05)** to be settled before architecture approval, because significant integrations must be understood.
4. **Exception-referral mechanism (SOI-10)** carried as detailed operational integration. It must be in place before lost/stolen is enabled.
5. **Consumer-access approval authority (SOI-07)** for the review to determine.
6. **Design-owner position.** Every decision remains Proposed. The design owner's adoption of them is not recorded.

Open risks and later-activity items that may legitimately remain: SOI-06, SOI-08, SOI-11, SASM-01 and the items in §5 of the open-items file.

This is a working view. Architecture approval rests with the designated architecture reviewer or review group through Digital Architecture Review ([solution-assessment-participants-guidance.md](../../../enterprise-inputs/guidance/solution-assessment-participants-guidance.md#architecture-approval)). The design owner cannot self-approve. REF-32 "does not approve the Solution Design".

## 6. Consistency checks

| # | Check | Result |
|---|---|---|
| 1 | Every `[Fact]` cites a registered client source within its recorded authority and scope | Pass. New facts cite REF-32 with their per-statement attribution: a named individual, or the section's authorities collectively. Two statements sit at the edge of their recorded scope and are qualified, not relied on beyond it: what Digital Banking can provide, and the ownership of operational handling. Control positions are labelled preliminary |
| 2 | No requirement restated more strongly, narrowly or broadly; tensions are XA items | Pass. AC16 and AC17 are referenced by key, and the diagram messages use the AC wording ("no usable or unusable status presented as confirmed"). Exact customer wording is left to RD-15. XA-02 and XA-04 record the remaining tensions |
| 3 | Assumptions and constraints separate; assumption fields complete; none stands in for a gap or business decision | Pass. SCON-04 and SCON-05 are client-stated control conditions, recorded with what they do not decide. The usability of the card-inquiry status for AC17 is kept as an open item (SOI-11), not an assumption |
| 4 | Every material choice has an AD with genuine alternatives | Pass. AD-04/C was reclassified as a detailed-design refinement on evidence, not removed. The TIF-03 mechanism is not decided as an AD, because no mechanism is evidenced |
| 5 | No decision worded or statused as decided or approved without evidence; escalation authorities named | Pass. All ADs Proposed. REF-32's feasibility and preliminary-guidance statements are not used as decision or approval evidence. No *Escalation required* status, since no exception is identified. SOI-07 records that the consumer-access approval authority is unknown |
| 6 | Every current-state gap has one design disposition; differences from the triage explained | Pass. Eleven gaps dispositioned (design §6.1); all now agree with the refreshed triage. The design's view on CS-05's T1 is explained |
| 7 | Every component and interface is a current-state key or TCMP/TIF, with one impact | Pass. CMP-01 to CMP-08; IF-01 to IF-03 and IF-05 to IF-08; TIF-01 to TIF-03; no TCMP. Card Servicing Operations is an operational team named in the evidence, shown as a participant, not inventoried as a component |
| 8 | Diagrams agree with the design; established, proposed and conditional are distinct | Pass. Both diagrams were regenerated from the revised entries. CMP-04's condition was removed; TIF-03 and Card Servicing Operations were added. The post-failure inquiry is Proposed; TIF-01 and TIF-02 stay Conditional. Open items SOI-04, SOI-08, SOI-10 and SOI-11 are shown as notes |
| 9 | Every story traced; no requirement shown as covered while its open item remains | Pass. F01-S01 traced, including AC16 (TR-08) and AC17 (TR-11). TR-02, TR-03, TR-05, TR-08, TR-09 and TR-11 carry their open items |
| 10 | Every required and conditionally required template section and supporting output present | Pass. Sections 1 to 23 present. Diagrams, component/dependency inventory (§9), interface inventory (§10), decision records (§19; AD-01 an ADR candidate, not created) and traceability (§5) are present |
| 11 | No person, role assignment, reviewer, owner, date or external identifier without client evidence | Pass. Aisha Rahman, Maya Shah, Daniel Mercer, Owen Clarke, Victor Chen, Sofia Bennett and Elena Park are named per REF-10, REF-11, REF-32 and REF-33. Laura Tremblay and Nina Patel are named only as evidence-pack leads. Sofia Bennett's organization is not assigned ownership of the referral handling. No reviewer named. No external IDs |
| 12 | Detail at the level the design standard sets | Pass |
| 13 | Every SOI, XA, RSK and gap referenced exists in its home, and vice versa | Pass. SOI-01 to SOI-11, XA-01 to XA-05, RSK-01 to RSK-08, CS-01 to CS-06, CSG-001 to CSG-005 |
| 14 | Every owned artifact states its provisional status and non-approval | Pass |

## 7. History

- 2026-12-03: Created (New pass). Outcome: Not ready for architecture review. Workflow status: Clarifications raised: awaiting evidence (SOI-01 to SOI-04).
- 2026-12-04: Revision pass.
  - Outcome changed to *Ready for architecture review with stated conditions*. Workflow status changed to *Revision completed: stopping for user review*. Cause: REF-32 answers SOI-01 and, in material part, SOI-02. SOI-03 was decided by Maya Shah and accepted as AC16 and AC17 (REF-09, REF-33). SOI-04 preliminary guidance permits the provisional design to proceed.
  - *Superseded*, quoted:
    - Outcome "Not ready for architecture review".
    - Workflow status "Clarifications raised: awaiting evidence (SOI-01, SOI-02, SOI-03, SOI-04)".
    - §5 reasons:
      - "1. Unresolved material design-driven business decision … → SOI-03, Maya Shah."
      - "2. Material decisions cannot be finalized. AD-01 and AD-04 depend on the servicing context the operations assume and on whether outcomes return in-session. → SOI-01."
      - "3. Operational viability not yet established for lost/stolen partial failures originating digitally. AD-05 depends on this. → SOI-02."
    - §2 statuses:
      - Business alignment, design-driven business decisions: "**Not supported**".
      - Architecture, material decisions: "Partly supported".
      - Feasibility, no known technical issue: "Supported with conditions … tested by SOI-01".
      - Operational viability: "Partly supported".
      - Open items: "Supported".

      The Open items row is now *Supported with conditions*, because REF-32 makes the conditional-verification route depend on an agreement not yet granted.
    - §6 check 8: "Defect fixed. A TIF-01 response in the J1 interaction diagram was prefixed 'Existing data:' …".
