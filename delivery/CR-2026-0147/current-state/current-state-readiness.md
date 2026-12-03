# Current-State Readiness for Target-State Design (Working): CR-2026-0147

> Workflow readiness view by the current-state-impact workflow. It is not client architecture
> approval, not a client readiness decision, and not an independent review.

**Readiness outcome:** Ready with material evidence gaps
**Workflow status:** Complete: stopping for user direction
**Last updated:** 2026-12-03

> The classification, impact, confidence and readiness terms below are owned by the current-state-impact workflow. They are not client-defined policy or terminology. The readiness outcome terms and triage results are workflow terms, not client policy. The client defines no terminology for readiness to begin target-state design.

Keys (SRC, CMP, IF, RIM, CSG) are workflow keys defined in [current-state-assessment.md](current-state-assessment.md); CS-nn are client gap IDs.

## 1. Basis

Applicable client material used for triage (applicability confirmed for this Moderate change by [SRC-07](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-start.md)):

- [Solution Readiness / Exit Criteria Standard](../../../enterprise-inputs/standards/solution-readiness-standard.md) (SRC-17). Used for T1 and for which items may remain open: "Architecture approval does not require zero open items"; items may remain for detailed API/interface design, low-level engineering design, UX refinements that do not alter architecture, and control evidence or subsequent assessment already identified; and "An item cannot remain unresolved if it could reasonably cause the organization to choose a fundamentally different architecture." Also: impacted systems, significant integrations and data flows must be understood, and unresolved control matters must remain explicit, before architecture approval.
- [Solution Design Standard and Architecture Review Guidance](../../../enterprise-inputs/standards/solution-design-standard.md) (SRC-16). Used for T2: "If existing component behaviour is unknown, investigate it or record the uncertainty"; unknowns remain visible; an open item "may progress beyond architecture if it does not invalidate the proposed architecture and an appropriate later owner/activity exists."
- [Solution Assessment Entry Standard](../../../enterprise-inputs/standards/solution-assessment-entry-standard.md) (SRC-15): detailed impacted-system analysis and interface specifications are not required at entry; "Discovering those is partly the purpose of solution assessment."
- [Solution Assessment Participants Guidance](../../../enterprise-inputs/guidance/solution-assessment-participants-guidance.md) (SRC-18): application/engineering representatives are authoritative for their own systems; control functions determine their own control conclusions. Used for the next-source column.
- Change-specific: SRC-07 states current-state architecture and impacted systems "remain legitimate Solution Assessment work". SRC-01 states its own status as "complete enough for impact assessment; identified evidence gaps remain open".

How applied: T1 asks whether the gap could reasonably cause a fundamentally different architecture (SRC-17). T2 asks whether option analysis can proceed by recording the uncertainty rather than inventing behaviour (SRC-16). A gap that must be resolved before architecture approval, but not before option analysis, is *Resolve before dependent decision*.

## 2. Readiness questions

| # | Question | Answer | Evidence and gaps |
|---|---|---|---|
| 1 | Is the relevant current landscape sufficiently understood? | Sufficient | Eight relevant components with responsibilities; seven with recorded owners and six with named confirming leads (SRC-01, SRC-08). SRC-01 states the evidence identifies the relevant landscape. The assisted tooling's identity and owner are not established (CSG-003), but it lies outside the digital inquiry path. |
| 2 | Are major current responsibilities and authority boundaries known? | Sufficient | System of record for card status and restrictions (CMP-04), authoritative address source (CMP-06), channel not a source of truth, restrictions enforced in the card-servicing environment (CON-01 to CON-03, CON-05). Gaps: CSG-003 (tooling owner); identity evidence comes from Digital Banking documentation, not the owning team (SRC-01 §9). |
| 3 | Are material interfaces and data flows sufficiently understood? | Partly | The inquiry path, assisted replacement path, address and fulfillment flows and identity context are established (IF-01 to IF-07). Not established: replacement exposure outside assisted tooling (CS-01), lost/stolen transaction boundary (CS-02), restriction and failure/status semantics (CS-03, CSG-004), fulfillment status visibility (CS-04), the calling component and any digital path to maintained address (CSG-001), identity interaction style (CSG-002). |
| 4 | Do unresolved gaps remain that could force a fundamentally different architecture? | Partly | Yes or Unclear for CS-01, CS-02, CS-05 and CSG-004 (§3). Each can be carried into option analysis as recorded uncertainty, but each must be resolved before the dependent target-state decisions are finalized. |

## 3. Gap triage

| Gap ID | Origin | T1 Architecture-shaping | T2 Safe option analysis | Triage result | Possible impact if open | Next investigation / source / activity |
|---|---|---|---|---|---|---|
| CS-01 | Client | **Yes.** Whether existing replacement operations can be consumed outside assisted tooling could decide between fundamentally different ways of reaching replacement servicing from the digital channel. | **Yes.** Options can be framed against the stated limitation (CON-06) with exposure recorded as unknown, without assuming an operation exists. | Resolve before dependent decision | Integration approach for digital replacement selected on an unknown; feasibility of any option relying on existing replacement capability unproven at architecture review. | Interface confirmation for Card Servicing API and Debit Card Management Platform (SRC-01 §3: "Exact reusable replacement operations require further interface confirmation"). SRC-01 names Owen Clarke (Card Technology) and Victor Chen (Card Platforms) as the leads who confirmed evidence for those systems; the client has not designated them as representatives for this assessment (SRC-08). |
| CS-02 | Client | **Yes.** Whether status change and replacement creation are one transaction, coordinated, or separate actions could fundamentally change how the lost/stolen invariant (BR-04) is satisfied, including consistency and failure handling. | **Yes.** SRC-01 enumerates the three possibilities; options can be analysed against each without assuming one. | Resolve before dependent decision | Design for the lost/stolen invariant and for what the customer is told on success (AC8, AC15, AC13) may not hold; any change to what the customer is told, or when the card becomes unusable, returns to Maya Shah (SRC-07). | Card Platforms technical evidence for Debit Card Management Platform (SRC-01 §2 attributes card-status authority to that platform; Victor Chen named as confirming lead). Business behaviour is already established by Sofia Bennett and is not the open matter. |
| CS-03 | Client | **No.** BR-03 requires refusal to be handled without bypassing restrictions; it does not require distinguishing individual restriction types (BR-02 note). Granularity affects routing detail and UX, not architecture. | **Yes.** | May continue into a later activity: detailed interface design within target-state design, and the RD-15 UX/servicing refinement (SRC-17 allows detailed API/interface design and UX refinements to remain open). | Routing to the appropriate assisted channel may be coarser than RD-15 later wants. | Interface confirmation for Card Servicing API / Debit Card Management Platform, as CS-01. Assisted-channel input: Sofia Bennett, within her authority for existing servicing rules (SRC-08, SRC-11). |
| CS-04 | Client | **No.** The accepted requirements call for no fulfillment status or delivery timeframe; fulfillment is an existing asynchronous capability (CON-04). | **Yes.** | May continue into a later activity: later servicing or UX work under RD-20, and detailed interface design (SRC-17). | If RD-20 later identifies a next step that depends on fulfillment status, a further integration need may appear. | Card Fulfillment Service evidence (Card Operations Technology; Rachel Morgan named as confirming lead, SRC-01). Activity per RD-20: later servicing or UX work. |
| CS-05 | Client | **Unclear.** If control assessment requires additional authentication or control treatment for replacement, particularly lost/stolen, identity integration could change materially. | **Yes.** SRC-17 allows unresolved control matters to remain explicit at architecture review provided none is known to invalidate the design; options can carry the question open. | Resolve before dependent decision | Authentication/identity treatment chosen before control applicability is known could be invalidated. | Control applicability assessment: control functions determine their own applicability and conclusions (SRC-18); Daniel Mercer coordinates identification of control participants (SRC-05 round 1, SRC-09). Identity capability evidence: Identity & Access Engineering owns the service (SRC-01); no lead is named (SRC-08). Relates to RD-09. |
| CS-06 | Client | **No.** Address change is out of scope (F01 Out of scope; RD-17), and the authoritative address source is established (CON-03). The open rules concern servicing guidance. | **Yes.** | May continue into a later activity: servicing input and UX refinement under RD-15 (SRC-17 allows UX refinements that do not alter architecture). | Guidance for customers whose maintained address is unsuitable may be incomplete. | Sofia Bennett, within her authority for existing debit-card servicing rules (SRC-08: "available where existing debit-card servicing behaviour requires clarification"). |
| CSG-001 | Workflow | **No.** The authoritative source of maintained address is established (CON-03) whatever the current access path is; the gap affects which integration is used, not the architecture's shape. | **Yes.** | May continue into a later activity: integration analysis within target-state design, to be settled before architecture approval (SRC-17 requires significant integrations and data flows to be understood). | The delivery-destination requirement (BR-05) could rely on an access path that does not exist today. | Customer Profile Service evidence (Customer Platforms; Laura Tremblay named as confirming lead, SRC-01) and Experience API evidence (Digital Banking Services; Nina Patel named as confirming lead, SRC-01). Designation as representatives not stated (SRC-08). |
| CSG-002 | Workflow | **No.** The identity responsibilities and context are established; the style and mechanism are interaction detail. | **Yes.** | May continue into a later activity: detailed interface design within target-state design, and control assessment where CS-05 needs it (SRC-17). | Identity-context handling for a new transaction may need rework once the mechanism is known. | Not established. The owning teams are recorded (Digital Banking Engineering for CMP-01; Identity & Access Engineering for CMP-07, no named lead). |
| CSG-003 | Workflow | **No.** The tooling's architectural relevance is carried by CS-01; its identity and owner do not by themselves shape the architecture. | **Yes.** | May continue into a later activity: dependency and ownership identification within target-state design (SRC-19 allows "unresolved ownership where applicable" in the impacted-component inventory). | A dependency could be missed if target-state design relates to existing assisted replacement capability. | Not established. |
| CSG-004 | Workflow | **Unclear.** If underlying replacement outcomes are not synchronously determinable or distinguishable, how acceptance is determined and confirmed to the customer could change fundamentally. Maya Shah places the distinction among receipt, validation, acceptance and processing in subsequent solution work (SRC-06 C02). | **Yes.** Options can carry the uncertainty explicitly. | Resolve before dependent decision | Confirmation (AC1, AC12), the "not told submitted unless it succeeded" requirement (AC13) and the lost/stolen invariant (AC15) could be designed on semantics that do not exist. | Interface documentation for Card Servicing API / Debit Card Management Platform, as CS-01 (SRC-01 §6). |

## 4. Before target-state design

None.

## 5. Open into target-state design and later activities

### 5.1 Resolve before dependent decision

Option analysis may proceed with these open. The named target-state decisions cannot be finalized, and under SRC-17 the items cannot remain unresolved at architecture approval if they could change the architecture fundamentally.

- **CS-01:** how a digital replacement request reaches replacement servicing; whether, and which, existing replacement capability is used.
- **CS-02:** how the BR-04 lost/stolen invariant is satisfied, including consistency and failure handling between card-status change and replacement creation.
- **CS-05:** authentication and identity treatment for replacement, particularly lost/stolen, pending control applicability.
- **CSG-004:** how submission/acceptance outcomes are determined and represented to the customer (confirmation; BR-03 outcomes).

### 5.2 May continue into a later activity

- **CS-03:** detailed interface design; RD-15 UX/servicing refinement.
- **CS-04:** later servicing or UX work under RD-20; detailed interface design.
- **CS-06:** servicing input and UX refinement under RD-15.
- **CSG-001:** integration analysis within target-state design, before architecture approval.
- **CSG-002:** detailed interface design; control assessment where CS-05 needs it.
- **CSG-003:** dependency and ownership identification within target-state design.

## 6. Recommended evidence gathering and questions

Recommendations only. No evidence questions are raised, because the outcome is not *Not ready for target-state design*.

- Seek interface confirmation for Card Servicing API and Debit Card Management Platform covering replacement operation exposure, the lost/stolen transaction boundary, and outcome/failure semantics (CS-01, CS-02, CS-03, CSG-004). These four gaps share one source area, so one investigation may address them together. Sources as in §3.
- Ask the control functions to determine the applicability of authentication/control treatment for replacement (CS-05, RD-09), coordinated as SRC-05 and SRC-09 record.
- Confirm the current access path to maintained address information (CSG-001) with the Customer Profile Service and Experience API owning teams.
- Any new evidence must be recorded under `enterprise-inputs/changes/CR-2026-0147/` with provider, role and date before it can resolve a gap here.

## 7. Consistency checks

| # | Check | Result |
|---|---|---|
| 1 | Every `[Fact]` and `[Constraint]` cites a registered authoritative source within its recorded scope; no fact rests on a requirement, delivery output or recorder's note. | Pass. Facts cite SRC-01 (technical), SRC-02 (servicing business behaviour, SME scope) or SRC-08 (participant record). Recorder's notes are registered as context only. |
| 2 | Every client gap ID in the evidence appears in the gap register, unchanged; every workflow gap uses `CSG-nnn` and is labelled *Workflow*. | Pass. CS-01 to CS-06 unchanged; CSG-001 to CSG-004 labelled Workflow; the CS/CSG prefix similarity is noted. |
| 3 | Every gap in the register is triaged in the readiness file, and every gap referenced anywhere exists in the register. | Defect fixed. The CS-01 "Affects" entry omitted CMP-02, which the components inventory links to CS-01; added. All ten gaps triaged. |
| 4 | Every component and interface has an impact classification with its basis; no *Potential* has been promoted without evidence. | Pass. CMP-05, CMP-07, CMP-08, IF-04, IF-05, IF-07 kept Potential. CMP-03 is Confirmed (consideration) with Medium confidence and the source's "expected" qualifier kept. |
| 5 | Every diagram node and edge maps to an inventory key; every in-scope inventory entry with an established relationship appears; gap-affected elements are marked as uncertain. | Pass. IF-06 shown as a node annotation because its source end is not an inventoried component; identity and IF-04/IF-06 steps whose style is not established are shown as notes. |
| 6 | No artifact proposes a target architecture, new component, API, technology, integration pattern or decision, or a future interaction. | Pass. Matters needing a decision carry only `[Target-state decision required]`. |
| 7 | No requirement is restated more strongly, narrowly or broadly than the accepted package. | Defect fixed. §3 of the assessment listed requirement keys without links; links to the feature and story sections were added. No requirement wording was changed. |
| 8 | No person, owner, role assignment, resolution activity or date appears without client evidence. | Pass. Leads are named only as SRC-01 names them, with SRC-08's caveat that they are not designated representatives. Next sources say "Not established" where the evidence gives none. |
| 9 | Every assumption has its four fields and does not stand in for a gap. | Pass. No assumptions. |
| 10 | The readiness outcome follows from the triage and readiness questions, not from artifact completeness. | Pass. No gap is *Resolve before target-state design* and no question is Insufficient; question 3 is Partly and four gaps are *Resolve before dependent decision*, so the outcome is *Ready with material evidence gaps*. |

## 8. History

- 2026-12-03: Created. Outcome: Ready with material evidence gaps. Workflow status: Complete: stopping for user direction. No evidence questions raised.
