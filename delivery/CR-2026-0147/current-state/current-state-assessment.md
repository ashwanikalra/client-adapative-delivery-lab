# Current-State & Impact Assessment (Working): CR-2026-0147

> Working artifact of the current-state-impact workflow, an intermediate architecture-working
> capability. It is not a client lifecycle stage or client-mandated artifact, not the Solution
> Design, and not architecture approval. It describes the current state and proposes no target state.

**Request:** Enable customers to request replacement of an existing debit card through digital banking ([intake-record.md — Title](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md))
**Classification:** Moderate digital-channel enhancement ([intake-record.md — Initial change classification](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md); rationale in [client-clarifications.md](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md#initial-classification-rationale))
**Accepted requirements:** [feature.md](../requirements/feature.md) (F01) and [user-stories.md](../requirements/user-stories.md) (F01-S01) · acceptance [business-acceptance.md](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md), Maya Shah, accountable business/product owner, recorded 2026-12-01 (date given not stated)
**Readiness outcome:** Ready with material evidence gaps (see [current-state-readiness.md](current-state-readiness.md))
**Last updated:** 2026-12-03

All keys in this artifact set (SRC, CMP, IF, CON, ASM, RIM, CSG, EQ) are workflow keys, not client identifiers.

**Key collision note.** The client's evidence gap IDs `CS-01` to `CS-06` ([SRC-01 §8](../../../enterprise-inputs/changes/CR-2026-0147/current-state-evidence-pack.md)) are client identifiers and are kept exactly. Workflow-identified gaps use `CSG-nnn`. The two prefixes look alike but are different series. Requirement keys (F01, FB, BR, F01-S01-ACn), discovery keys (RD-nn) and review keys (IR-001-…) are delivery workflow keys from earlier activities, not client identifiers.

> The classification, impact, confidence and readiness terms below are owned by the current-state-impact workflow. They are not client-defined policy or terminology.

## 1. Purpose and scope

This assessment establishes, from authoritative client evidence, the current landscape relevant to CR-2026-0147 and where the accepted requirements touch it, so that target-state solution design can start without inventing current-state facts.

It covers: the existing debit-card information path in Digital Banking, the existing assisted replacement servicing path, the systems of record and authoritative sources involved, current interfaces and data movement, the authentication context, and relevant operational behaviour.

It does not cover: target-state options, architecture decisions, component or interface design, control assessment, or the Solution Design. The client places current-state architecture and impacted systems within Solution Assessment work ([SRC-07](#2-source-and-evidence-register)); this artifact is a working input to that work, not a substitute for the Solution Design's current-state context (template §6) or its inventories.

The component and interface inventories are in [current-state-components.md](current-state-components.md) and [current-state-interfaces.md](current-state-interfaces.md). Diagrams are in [current-state-context-diagram.md](current-state-context-diagram.md) and [current-state-flow-diagram.md](current-state-flow-diagram.md).

## 2. Source and evidence register

| Ref | Source (link) | Provided by (role) | Type | Authority and scope as recorded | Used for |
|---|---|---|---|---|---|
| SRC-01 | [current-state-evidence-pack.md](../../../enterprise-inputs/changes/CR-2026-0147/current-state-evidence-pack.md) | Client Delivery Lead | Current-state technical evidence (with business servicing evidence in §2) | Component responsibilities and ownership from the current Digital Banking/Card Servicing application catalog and architecture documentation, confirmed by responsible application/platform leads; interaction behaviour cross-checked against current interface specifications and targeted code analysis (§1, §3). Per-source scope in its §9 register: each named lead for their own system; Sofia Bennett (Servicing SME) for existing servicing eligibility and damaged/lost/stolen business behaviour; the requirements package only to distinguish requirement from current capability. No source in the §9 register is from Identity & Access Engineering; identity interaction responsibilities are supported by the Digital Banking application architecture documentation (§9 register row). Accepted as the authoritative current-state input for this exercise; the missing author and preparation date are not being pursued (pack header, decision relayed 2026-12-03 by the workspace user, relaying role not stated). Pack status as stated: "Current-state discovery complete enough for impact assessment; identified evidence gaps remain open." | All current-state facts, constraints CON-01 to CON-06, client gaps CS-01 to CS-06 |
| SRC-02 | [discovery-responses-round-2.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-2.md) | Client Delivery Lead (returned); Sofia Bennett, debit-card servicing SME (RD-11 servicing rules); Maya Shah, accountable business/product owner (RD-10, RD-11 decisions) | Business servicing evidence; Client acceptance or positions | Sofia Bennett: authoritative for existing debit-card servicing rules. Maya Shah: business decisions. Not authoritative for technical behaviour. | Existing servicing eligibility rules and scenario card treatment (business behaviour only) |
| SRC-03 | [discovery-responses-round-3.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-3.md) | Client Delivery Lead (returned); Maya Shah (decisions as recorded) | Client acceptance or positions | Business decisions RD-13, RD-17, lost/stolen invariant, address-change scope boundary; Client Delivery Lead interpretation that "successfully submitted" and "accepted" mark the same business boundary, with instruction not to decompose the internal sequence in requirements. | Business context for RIM rows; scope boundary on address change |
| SRC-04 | [intake-record.md](../../../enterprise-inputs/changes/CR-2026-0147/intake-record.md) | Digital Banking Product (requestor); updates authorized by the Client Delivery Lead and Maya Shah | Client acceptance or positions | Title, classification, scope, exclusions, known constraints, known dependencies (current positions per superseded markers). | Header, CON-07, CON-08 |
| SRC-05 | [client-clarifications.md](../../../enterprise-inputs/changes/CR-2026-0147/client-clarifications.md) | Client Delivery Lead | Client acceptance or positions | Classification rationale; handling of open items (impacted systems, technical dependencies and control implications "may only become fully understood during solution or control assessment"); control-participant coordination (round 1). | Context for open items; next role for control participation |
| SRC-06 | [business-acceptance.md](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md) | Maya Shah, accountable business/product owner (relayed by the workspace user, relaying role not stated) | Client acceptance or positions | Business acceptance of the current requirements package; deferred items may continue; C02 distinction "among receipt, validation, acceptance or processing belongs to subsequent solution work"; not architecture, control, UX or solution-design approval. | Business baseline (§3) |
| SRC-07 | [solution-assessment-start.md](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-start.md) | Client Delivery Lead | Client acceptance or positions | Applicability of reusable solution material to this change; entry conditions satisfied; starting position; current-state architecture "not considered established merely because the business requirements are understood"; minimum diagram set for this change; Maya Shah as business authority for design-driven changes. | Applicability; scope of this activity |
| SRC-08 | [solution-assessment-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-participants.md) | Client Delivery Lead | Client acceptance or positions | Role holders for Solution Assessment; named system leads recorded "as evidence sources and responsible system leads only", not as designated application/engineering representatives; Enterprise Identity Service has no named lead in the evidence pack. | Owner/lead fields; next-source fields |
| SRC-09 | [discovery-participants.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-participants.md) | Client Delivery Lead | Client acceptance or positions | Role holders for requirements discovery; Daniel Mercer coordinates identification of control participants. | Next-role fields |
| SRC-10 | [discovery-responses-round-1.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-1.md) | Client Delivery Lead (returned); Maya Shah (decisions) | Client acceptance or positions | RD-06 constraints; instruction that no speculative regulatory, security, fraud or technical constraints be added. | CON-08 corroboration; constraint discipline |
| SRC-11 | [discovery-responses-round-4.md](../../../enterprise-inputs/changes/CR-2026-0147/discovery-responses-round-4.md) | Client Delivery Lead | Client acceptance or positions | RD-19: Daniel Mercer coordinates subsequent delivery participation; architecture and control representatives confirmed when those assessments begin; Sofia Bennett contributes to servicing questions within her authority. | Next-role fields |
| SRC-12 | [owner-confirmation.md](../../../enterprise-inputs/changes/CR-2026-0147/owner-confirmation.md) | Client Delivery Lead | Client acceptance or positions | Maya Shah as accountable business/product owner. | Business authority |
| SRC-13 | [feature.md](../requirements/feature.md) | Delivery output, accepted by Maya Shah (SRC-06) | Accepted requirements | Authoritative for business intent only. | RIM rows |
| SRC-14 | [user-stories.md](../requirements/user-stories.md) | Delivery output, accepted by Maya Shah (SRC-06) | Accepted requirements | Authoritative for business intent only. | RIM rows |
| SRC-15 | [solution-assessment-entry-standard.md](../../../enterprise-inputs/standards/solution-assessment-entry-standard.md) | Client Delivery Lead | Governing material | Moderate digital-channel enhancements. | Entry check; "detailed impacted-system analysis ... not required as entry inputs" |
| SRC-16 | [solution-design-standard.md](../../../enterprise-inputs/standards/solution-design-standard.md) | Client Delivery Lead | Governing material | Moderate digital-channel enhancements (Solution Assessment & Design). | Evidence and authority; assumptions; unknowns; level of detail |
| SRC-17 | [solution-readiness-standard.md](../../../enterprise-inputs/standards/solution-readiness-standard.md) | Client Delivery Lead | Governing material | Moderate digital-channel enhancements. | Gap triage: items that may remain open; "cannot remain unresolved if it could reasonably cause ... a fundamentally different architecture" |
| SRC-18 | [solution-assessment-participants-guidance.md](../../../enterprise-inputs/guidance/solution-assessment-participants-guidance.md) | Client Delivery Lead | Governing material | Moderate digital-channel enhancements. | Authority scope of application representatives, SMEs and control functions |
| SRC-19 | [solution-design-template.md](../../../enterprise-inputs/templates/solution-design-template.md) | Client Delivery Lead | Governing material | Moderate digital-channel enhancements. | What the Solution Design expects of current-state context (§6), impacted-component and interface inventories |
| SRC-20 | [delivery-principles.md](../../../enterprise-inputs/guidance/delivery-principles.md) | Client Delivery Lead | Governing material | All delivery activities. | Progressive resolution of open items; information history |
| SRC-21 | [initial-change-classification-model.md](../../../enterprise-inputs/standards/initial-change-classification-model.md) | Client | Governing material | Classification definitions. | Moderate: "Standard architecture and control-applicability assessments are expected" |
| SRC-22 | [requirements-readiness-assessment.md](../requirements/requirements-readiness-assessment.md) | Requirements-elaboration workflow | Delivery context (not client evidence) | Working self-check. | Declared state and open items RD-08, RD-09, RD-15, RD-20 |
| SRC-23 | [independent-review-001.md](../requirements-reviews/independent-review-001.md) | Requirements-reviewer workflow | Delivery context (not client evidence) | Advisory review; outcome "No blocking findings". | Deferred items bearing on current state |
| SRC-24 | [review-findings-tracker.md](../requirements/review-findings-tracker.md) | Requirements-elaboration workflow | Delivery context (not client evidence) | Finding dispositions. | C01, C02 deferred into solution work; L01 (RD-08) deferred to solution assessment |

**Governing material applied.** SRC-15 to SRC-20 are each stated to apply to Moderate digital-channel enhancements (SRC-20 to all delivery activities), and SRC-07 confirms that the reusable Solution Assessment & Design material applies to CR-2026-0147. Solution assessment is the activity they govern. SRC-16 and SRC-17 are used for gap triage and the treatment of unknowns and assumptions; SRC-18 for authority scope; SRC-19 for what the Solution Design will later need. SRC-21 is used for context only.

**Material considered but not applied.**

- [requirements-readiness-standard.md](../../../enterprise-inputs/standards/requirements-readiness-standard.md), [requirements-quality-guidance.md](../../../enterprise-inputs/guidance/requirements-quality-guidance.md), [requirements-discovery-guidance.md](../../../enterprise-inputs/guidance/requirements-discovery-guidance.md), [feature-template.md](../../../enterprise-inputs/templates/feature-template.md), [user-story-template.md](../../../enterprise-inputs/templates/user-story-template.md): govern requirements elaboration, not current-state assessment. Not re-applied; the requirements package is taken as accepted (SRC-06).
- [intake-readiness-standard.md](../../../enterprise-inputs/standards/intake-readiness-standard.md), [intake-review-guidance.md](../../../enterprise-inputs/guidance/intake-review-guidance.md), [change-request-template.md](../../../enterprise-inputs/templates/change-request-template.md): govern intake.
- `enterprise-inputs/changes/CR-2026-0193/`: a different change.

**Registered as context only (not client evidence).** The two *Recorder's notes* in SRC-01 (§8: gaps have no named owner or resolution activity; §9: no register source from Identity & Access Engineering). Both points are also visible in the client content itself (SRC-01 §8 names no owner; SRC-01 §9 register lists no Identity & Access Engineering source; SRC-08 records no named lead), which is what this assessment cites.

**Business acceptance coverage.** SRC-06 identifies the accepted package as unchanged since commit `822b801` (identification recorded by the main agent). Since then, commit `0c28ba1` changed [feature.md](../requirements/feature.md) and [user-stories.md](../requirements/user-stories.md) only to record the acceptance itself (maturity lines, story-table maturity, open-question line and History); no requirement, business rule or acceptance criterion changed. The acceptance therefore covers the current content.

## 3. Accepted business context

Business baseline: F01 and F01-S01 as accepted ([Requirement: F01](../requirements/feature.md), [Requirement: F01-S01](../requirements/user-stories.md)). Requirements are referenced by key and are not restated here.

FB keys are in [feature.md — High-level functional requirements](../requirements/feature.md#high-level-functional-requirements), BR keys in [feature.md — Business rules](../requirements/feature.md#business-rules), and AC keys in [user-stories.md — Acceptance criteria](../requirements/user-stories.md#acceptance-criteria).

- Scope, supported scenarios and eligibility: [Requirement: FB-01], [Requirement: BR-01], [Requirement: BR-02], [Requirement: F01-S01-AC2], [Requirement: F01-S01-AC5], [Requirement: F01-S01-AC9], [Requirement: F01-S01-AC10].
- Review, submission and confirmation: [Requirement: FB-02], [Requirement: FB-04], [Requirement: BR-05], [Requirement: F01-S01-AC1], [Requirement: F01-S01-AC11], [Requirement: F01-S01-AC12].
- Cannot be completed digitally: [Requirement: FB-03], [Requirement: BR-03], [Requirement: F01-S01-AC4], [Requirement: F01-S01-AC13], [Requirement: F01-S01-AC14].
- Existing-card treatment: [Requirement: FB-05], [Requirement: BR-04], [Requirement: F01-S01-AC7], [Requirement: F01-S01-AC8], [Requirement: F01-S01-AC15].
- Exclusions bearing on current state: address change within the journey, status-only lost/stolen reporting, temporary suspension, expiry/renewal ([feature.md — Out of scope](../requirements/feature.md#out-of-scope)).

**Deferred or open items bearing on current state** (delivery context, SRC-22 to SRC-24; the deferrals themselves rest on SRC-06):

- **RD-08** (additional impacted capabilities, systems and dependencies; carried to solution assessment; IR-001-L01). This assessment contributes current-state input to it. It does not close RD-08, which belongs to the requirements workflow.
- **RD-09** (control implications, including lost/stolen differences; control assessment; IR-001-L02). Relates to CS-05.
- **RD-15** (exact assisted channel, wording and presentation; IR-001-L03). Relates to CS-03 and CS-06.
- **RD-20** (business-level next steps identified by later work; IR-001-L04). Relates to CS-04.
- **IR-001-C02** (distinction among receipt, validation, acceptance and processing): Maya Shah places it in "subsequent solution work" (SRC-06 — C02). Relates to CS-02 and CSG-004.
- **IR-001-C01** (damaged-card treatment stated permissively): a visible refinement consideration (SRC-06 — C01). No current-state gap arises from it.

## 4. Current-state summary

### 4.1 Landscape and responsibilities

- Eight current components are relevant: [CMP-01 to CMP-08](current-state-components.md). Seven are named with an owning team in the evidence [Fact: SRC-01]. The eighth, the existing card-servicing tooling used by servicing representatives (CMP-08), is named only by function; its system name and owner are not established [Gap: CSG-003].
- Debit Card Management Platform (CMP-04) is the system of record for debit-card lifecycle/status and executes established debit-card servicing actions [Fact: SRC-01]. It and established card-servicing processes are authoritative for card status and servicing restrictions [Fact: SRC-01].
- Customer Profile Service (CMP-06) is the authoritative source of maintained customer mailing-address information used by servicing [Fact: SRC-01] [Constraint: CON-03].
- The Digital Banking Channel (CMP-01) does not independently determine authoritative card status [Fact: SRC-01], and current channel code does not contain a complete duplicate implementation of the replacement eligibility rules [Fact: SRC-01].
- No current end-to-end digital self-service replacement journey exists [Fact: SRC-01]. Replacement today is primarily an assisted-servicing process [Fact: SRC-01].

### 4.2 Runtime and servicing flows

Both flows are drawn in [current-state-flow-diagram.md](current-state-flow-diagram.md).

- **Card information in Digital Banking.** The customer authenticates; the channel uses the authenticated customer context; Digital Banking Experience API retrieves card information through Card Servicing API, which obtains it from Debit Card Management Platform; the channel presents it (IF-01, IF-02, IF-03) [Fact: SRC-01].
- **Assisted replacement.** A servicing representative uses existing card-servicing tooling to identify customer and card, establish the scenario, apply existing eligibility and restrictions, initiate an eligible replacement, obtain/use maintained delivery-address information, and initiate fulfillment through the existing card-management/fulfillment process [Fact: SRC-01].
  - **Damaged:** the existing card can remain active during the normal replacement period; an applicable servicing condition can require different treatment [Fact: SRC-01] (business behaviour per Sofia Bennett, SRC-02).
  - **Lost/stolen:** the existing card is made unusable as part of accepting replacement, which then progresses into fulfillment [Fact: SRC-01]. Whether card-status change and replacement creation are one transactional operation, coordinated operations or separate servicing actions is not established, and no assumption is to be made [Gap: CS-02].
- Existing servicing eligibility rules confirmed by Sofia Bennett are listed in SRC-01 §2 and SRC-02 RD-11 [Fact: SRC-02] (business servicing behaviour, within the SME's scope).

### 4.3 Interfaces and interaction styles

Seven current interactions are inventoried in [current-state-interfaces.md](current-state-interfaces.md).

- The digital card-inquiry path (IF-01 to IF-03) is synchronous [Fact: SRC-01]. For IF-03 the evidence qualifies this as "for relevant existing operations" [Fact: SRC-01].
- No debit-card replacement operation is currently exposed to the channel (IF-01), and the Experience API → Card Servicing API interface does not currently expose the complete assisted replacement capability (IF-02) [Fact: SRC-01] [Constraint: CON-06].
- Replacement exists via an existing enterprise servicing integration from assisted-servicing tooling to the platform (IF-04). This does not establish that the same operation is suitable or available for direct digital-channel invocation [Fact: SRC-01] [Gap: CS-01].
- Fulfillment initiation (IF-05) is asynchronous downstream processing after an accepted servicing request [Fact: SRC-01].
- The existing servicing process obtains maintained address information from Customer Profile Service synchronously (IF-06) [Fact: SRC-01]. Which component makes this call, and whether any current Digital Banking path reaches maintained address information, is not established [Gap: CSG-001].
- Identity context reaches the channel through the established identity flow (IF-07) [Fact: SRC-01]; its interaction style and mechanism are not described [Gap: CSG-002].

### 4.4 Significant data movement

- **Identity/session context:** received by Digital Banking through the established identity flow and propagated to authorized downstream servicing interactions [Fact: SRC-01].
- **Card information:** originates from Debit Card Management Platform and is exposed through Card Servicing API and Digital Banking Experience API [Fact: SRC-01].
- **Replacement/servicing information:** in the assisted process, scenario and servicing information pass into the card-management servicing process [Fact: SRC-01].
- **Delivery information:** maintained address information is obtained from Customer Profile Service for the established fulfillment process [Fact: SRC-01]. The current process does not establish an independent replacement-specific address as authoritative [Fact: SRC-01].
- **Fulfillment information:** an accepted replacement produces information for downstream fulfillment, which continues outside the initiating servicing interaction [Fact: SRC-01]. What fulfillment status is available to upstream consumers afterwards is not established [Gap: CS-04].
- Current evidence does not indicate that Digital Banking stores its own authoritative copy of card status, replacement eligibility or fulfillment status [Fact: SRC-01].

### 4.5 Authentication and identity context

- Enterprise Identity Service (CMP-07) performs customer authentication; Digital Banking receives established identity/session context; downstream Experience API interactions maintain the customer context necessary for authorized servicing calls; card information returned for display is associated with the authenticated customer's banking relationship [Fact: SRC-01].
- There is no existing digital debit-card replacement transaction [Fact: SRC-01]. Whether authenticated-session context alone satisfies authentication/control expectations for replacement, particularly lost/stolen, is not established [Gap: CS-05]. SRC-01 frames it as an applicability question for subsequent assessment; under SRC-18 the appropriate control functions determine their own control conclusions.
- The evidence on identity interactions comes from Digital Banking application architecture documentation; no source from the owning team, Identity & Access Engineering, is in the evidence register, and no lead is named for this service [Fact: SRC-01] [Fact: SRC-08].

### 4.6 Operational behaviour

- Failures retrieving card information are handled through Digital Banking's standard servicing-error behaviour; the channel does not reconstruct card state from locally cached information when the authoritative interaction fails [Fact: SRC-01].
- Assisted replacement contains two materially different concepts: acceptance/initiation of the servicing request, and downstream physical-card fulfillment. "Replacement request accepted" is not equivalent to "replacement card produced" or "delivered" [Fact: SRC-01].
- Existing servicing tooling can distinguish a request that cannot be accepted because of a servicing restriction from downstream fulfillment processing after acceptance [Fact: SRC-01]. The exact machine-consumable restriction information is not completely established [Gap: CS-03], and detailed failure/status semantics of the underlying replacement interfaces are not completely documented for reuse outside assisted servicing [Gap: CSG-004].
- Card Platform and Card Fulfillment operations have production monitoring and support ownership [Fact: SRC-01]. No Digital Banking operational dashboard or support procedure exists for digital debit-card replacement, because the journey does not exist [Fact: SRC-01].

## 5. Requirements-to-impact mapping

"Current component / interface" means the evidence connects the requirement to that current element. It does not mean target-state design will use it.

| RIM | Requirement / behaviour | Current component / interface | Supporting evidence | Confirmed impact or impact hypothesis | Confidence | Gap |
|---|---|---|---|---|---|---|
| RIM-01 | Replacement journey in authenticated digital banking ([FB-01](../requirements/feature.md#high-level-functional-requirements), [F01-S01-AC1](../requirements/user-stories.md#acceptance-criteria), AC2) | CMP-01 | SRC-01 §1, §2, §7.6 | **Confirmed impact.** The accepted requirement needs a replacement journey within the existing authenticated digital-banking experience; CMP-01 is that experience and currently provides no debit-card replacement. Establishes change. | High | None |
| RIM-02 | Identify the card and replacement reason ([FB-04](../requirements/feature.md#high-level-functional-requirements), [F01-S01-AC5](../requirements/user-stories.md#acceptance-criteria)) | CMP-01, IF-01, CMP-02, IF-02, CMP-03, IF-03, CMP-04 | SRC-01 §2, §3, §4 | **Confirmed impact.** The requirement needs the customer to identify their card; the customer's debit cards are currently displayed in CMP-01 from authoritative data via the synchronous IF-01 → IF-03 path. Establishes consideration. No current digital capture of a replacement reason exists; in assisted servicing the representative establishes the scenario. | High | None |
| RIM-03 | Eligibility determined by existing servicing rules ([BR-02](../requirements/feature.md#business-rules), [F01-S01-AC9](../requirements/user-stories.md#acceptance-criteria), AC10) | CMP-04, IF-03, CMP-03, CMP-08 | SRC-01 §2, §7.1, §7.2; SRC-02 RD-11 | **Confirmed impact.** The requirement needs eligibility per the existing standard replacement rules without bypassing servicing restrictions; CMP-04 and established card-servicing processes are authoritative for status and restrictions, and current channel code does not duplicate the rules. Establishes consideration. What eligibility and restriction information can currently be consumed outside assisted tooling is not established. | Medium | CS-01, CS-03 |
| RIM-04 | Request cannot be completed digitally ([BR-03](../requirements/feature.md#business-rules), [F01-S01-AC4](../requirements/user-stories.md#acceptance-criteria), AC10, AC13, AC14) | CMP-04, IF-03, CMP-03, IF-02, CMP-02 | SRC-01 §6 | **Impact hypothesis.** Meeting BR-03 (including not telling the customer a request was submitted unless it was) depends on what outcome information current replacement interfaces expose. Existing tooling distinguishes restriction refusal from post-acceptance fulfillment, but machine-consumable restriction information and failure/status semantics are not established for reuse outside assisted servicing. | Low | CS-03, CSG-004, CS-01 |
| RIM-05 | Lost/stolen: existing card unusable on successful acceptance; never represented as accepted while still usable ([BR-04](../requirements/feature.md#business-rules), [F01-S01-AC8](../requirements/user-stories.md#acceptance-criteria), AC15) | CMP-04, IF-03, IF-04 | SRC-01 §2, §7.1; SRC-02 RD-11 | **Confirmed impact.** The requirement needs the existing card made unusable on acceptance; today this happens at the system of record (CMP-04) as part of accepting an assisted lost/stolen replacement. Establishes consideration. The technical boundary between status change and replacement creation is not established. `[Target-state decision required]` on how the invariant is satisfied. | Medium | CS-02, CS-01, CSG-004 |
| RIM-06 | Damaged: existing card may remain usable unless a servicing condition requires otherwise ([BR-04](../requirements/feature.md#business-rules), [F01-S01-AC7](../requirements/user-stories.md#acceptance-criteria)) | CMP-04 | SRC-01 §2; SRC-02 RD-11 | **Confirmed impact.** The requirement matches existing assisted damaged-card behaviour at CMP-04. Establishes consideration; the evidence establishes no conflict with current behaviour. | Medium (source qualifier: an applicable servicing condition can require different treatment) | None |
| RIM-07 | Delivery destination understandable before confirmation and shown in confirmation ([BR-05](../requirements/feature.md#business-rules), [F01-S01-AC11](../requirements/user-stories.md#acceptance-criteria), AC12); address change out of scope | CMP-06, IF-06 | SRC-01 §2, §3, §4, §7.3 | **Confirmed impact.** The requirement needs the delivery destination currently associated with the replacement; current replacement servicing uses the maintained address from CMP-06, the authoritative source, and establishes no independent replacement-specific address. Establishes consideration. No current Digital Banking interaction with CMP-06 is established, and rules for an address the customer says is unsuitable are incomplete. | Medium | CSG-001, CS-06 |
| RIM-08 | Successful-submission confirmation ([FB-02](../requirements/feature.md#high-level-functional-requirements), [BR-05](../requirements/feature.md#business-rules), [F01-S01-AC1](../requirements/user-stories.md#acceptance-criteria), AC12) | CMP-04, IF-03, IF-02, IF-01, IF-05, CMP-05 | SRC-01 §6; SRC-06 C02 | **Impact hypothesis.** The confirmation depends on a submission/acceptance outcome from the authoritative servicing path; current evidence separates acceptance/initiation from asynchronous fulfillment. The requirements do not call for fulfillment status or a delivery timeframe; fulfillment status visibility (CS-04) becomes relevant only if later work (RD-20) identifies next steps needing it. | Low | CS-01, CSG-004, CS-04 |
| RIM-09 | Authenticated customer using digital banking ([BR-02](../requirements/feature.md#business-rules) first condition); lost and stolen not assumed to have identical control requirements ([BR-01](../requirements/feature.md#business-rules)) | CMP-07, IF-07, CMP-01 | SRC-01 §5 | **Impact hypothesis.** The existing authenticated context is established; whether it suffices for replacement, particularly lost/stolen, is an open applicability question for control assessment. CMP-07 may be affected depending on that answer. | Low | CS-05, CSG-002 |
| RIM-10 | Human-assisted servicing remains available where digital completion is not possible ([BR-03](../requirements/feature.md#business-rules); CON-08) | CMP-08, IF-04 | SRC-01 §2, §3 | **Confirmed impact.** The requirement routes such customers to assisted servicing; replacement today is primarily assisted, using existing tooling. Establishes consideration of the existing assisted process as the destination; no change to it is established. The exact assisted channel is open (RD-15, delivery item). | Medium | CSG-003 |

## 6. Established constraints

| CON | Constraint (as stated) | Source | What the source says it does not decide, if stated |
|---|---|---|---|
| CON-01 | "Authoritative card lifecycle/status remains with Debit Card Management Platform. Digital Banking must not be treated as an independent source of truth for card status." | SRC-01 §7.1 | "These are current-state constraints. They do not themselves decide how the target solution must be structured." (applies to CON-01 to CON-06) |
| CON-02 | "Existing servicing restrictions are enforced within the established card-servicing environment. Current evidence does not support duplicating those rules as authoritative channel logic." | SRC-01 §7.2 | As CON-01 |
| CON-03 | "Customer Profile Service is the established authoritative source for maintained customer mailing-address information used by servicing." | SRC-01 §7.3 | As CON-01 |
| CON-04 | "Physical fulfillment is an existing downstream capability and is asynchronous relative to servicing initiation." | SRC-01 §7.4 | As CON-01 |
| CON-05 | "Digital Banking already operates through the Experience API/service layer for card information. Current channel behaviour does not directly integrate with Debit Card Management Platform." | SRC-01 §7.5 | As CON-01 |
| CON-06 | "There is no existing digital replacement interface exposed to Digital Banking. The existence of assisted replacement capability does not establish that an equivalent digital interface already exists." | SRC-01 §7.6 | As CON-01 |
| CON-07 | The capability "must operate within the bank's existing debit-card products and servicing model and is not intended to introduce a new debit-card product or redefine the underlying card product." | SRC-04 Known assumptions / constraints (also SRC-10 RD-06) | Not stated. Client business constraint carried in the accepted requirements. |
| CON-08 | "Human-assisted servicing must remain available for replacement situations that cannot be completed digitally." | SRC-04 Known assumptions / constraints (also SRC-10 RD-06) | Not stated. Client business constraint carried in the accepted requirements. |

The client instructed that no speculative regulatory, security, fraud or technical constraints be added (SRC-10 RD-06). None is added.

## 7. Architectural assumptions

None. No assumption was necessary; unknowns are recorded as gaps in §8.

## 8. Current-state evidence gaps

Client gap wording is in [SRC-01 §8](../../../enterprise-inputs/changes/CR-2026-0147/current-state-evidence-pack.md). SRC-01 names no owner or resolution activity for any client gap.

| Gap ID | Origin (Client / Workflow) | Gap (short; link to client wording where client-owned) | Affects (CMP / IF / RIM) | Status (Open / Resolved <date, SRC>) |
|---|---|---|---|---|
| CS-01 | Client | [Replacement operation exposure](../../../enterprise-inputs/changes/CR-2026-0147/current-state-evidence-pack.md): which replacement operations can appropriately be consumed outside assisted-servicing tooling | CMP-02, CMP-03, CMP-04, CMP-08; IF-02, IF-03, IF-04; RIM-03, RIM-04, RIM-05, RIM-08 | Open |
| CS-02 | Client | [Lost/stolen technical transaction boundary](../../../enterprise-inputs/changes/CR-2026-0147/current-state-evidence-pack.md): one transactional operation, coordinated operations or separate servicing actions; "No assumption should be made." | CMP-04; IF-03, IF-04; RIM-05 | Open |
| CS-03 | Client | [Detailed servicing-restriction response information](../../../enterprise-inputs/changes/CR-2026-0147/current-state-evidence-pack.md): exact machine-consumable information to distinguish restriction outcomes | CMP-03, CMP-04; IF-03; RIM-03, RIM-04 | Open |
| CS-04 | Client | [Fulfillment status visibility](../../../enterprise-inputs/changes/CR-2026-0147/current-state-evidence-pack.md): what fulfillment status is available to upstream servicing consumers after acceptance | CMP-05; IF-05; RIM-08 | Open |
| CS-05 | Client | [Authentication/control sufficiency](../../../enterprise-inputs/changes/CR-2026-0147/current-state-evidence-pack.md): whether replacement, particularly lost/stolen, requires additional authentication or control treatment | CMP-07, CMP-01; IF-07; RIM-09 | Open |
| CS-06 | Client | [Delivery-address servicing behaviour](../../../enterprise-inputs/changes/CR-2026-0147/current-state-evidence-pack.md): current operational rules when the customer says the maintained address is unsuitable | CMP-06; IF-06; RIM-07 | Open |
| CSG-001 | Workflow | Current access to maintained address information: SRC-01 states that the existing servicing process obtains it from Customer Profile Service but does not identify which component makes that call, and establishes no current Digital Banking Channel or Experience API interaction with Customer Profile Service. | CMP-06, CMP-01, CMP-02; IF-06; RIM-07 | Open |
| CSG-002 | Workflow | Identity interaction style and mechanism: SRC-01 establishes the responsibilities and the context passed, but not the interaction style or mechanism between Enterprise Identity Service and the Digital Banking Channel. | CMP-07; IF-07; RIM-09 | Open |
| CSG-003 | Workflow | Existing card-servicing tooling: SRC-01 names it only by function ("existing card-servicing tooling", "existing assisted-servicing tooling"); its system identity, owner and responsible lead are not established, and no lead in the SRC-01 §9 register covers it. | CMP-08; IF-04; RIM-10 | Open |
| CSG-004 | Workflow | Failure/status semantics of underlying replacement interfaces: SRC-01 §6 states they "have not yet been completely documented for reuse outside assisted servicing". This is broader than restriction responses (CS-03) and is not one of the client's numbered gaps. | CMP-03, CMP-04; IF-03, IF-04; RIM-04, RIM-05, RIM-08 | Open |

No conflict between sources was found. Triage is in [current-state-readiness.md §3](current-state-readiness.md#3-gap-triage).

## 9. Current-state conclusions

**Established.** The relevant landscape, its owning teams and its authority boundaries are known: Debit Card Management Platform is the system of record for card status and servicing restrictions; Customer Profile Service is authoritative for maintained address; Digital Banking holds no authoritative copy of card status, eligibility or fulfillment status, and reaches card information only through the Experience API and Card Servicing API on a synchronous path. Replacement exists today only as an assisted-servicing capability, with established damaged and lost/stolen card treatment, and with acceptance clearly separated from asynchronous fulfillment.

**Not established.** Whether and how existing replacement capability can be consumed outside assisted tooling (CS-01); the lost/stolen technical transaction boundary (CS-02); the outcome, restriction and failure information the underlying interfaces expose (CS-03, CSG-004); fulfillment status visibility (CS-04); authentication/control sufficiency for replacement (CS-05); address-related servicing rules and the current access path to maintained address (CS-06, CSG-001); identity interaction mechanics (CSG-002); and the identity and ownership of the assisted tooling (CSG-003).

**Where target-state assessment must focus.** On the gap between the requirement for digital replacement and the absence of any digital replacement interface (RIM-01, CON-06), on CS-01 and CS-02 together (they govern whether and how the lost/stolen invariant in RIM-05 can be met), on the outcome information needed to satisfy BR-03 and the confirmation (RIM-04, RIM-08), and on the CS-05 applicability question with the control functions. These are areas of focus, not recommendations.

## 10. Items target-state design must not assume

| # | Must not assume | Why | Basis |
|---|---|---|---|
| 1 | That an existing replacement operation is available or suitable for invocation from Digital Banking or the Experience API | The evidence establishes replacement only for assisted servicing and states this does not establish digital suitability. `[Target-state decision required]` on how a digital request reaches replacement servicing. | CON-06; CS-01 |
| 2 | That lost/stolen card-status change and replacement creation are one atomic operation (or that they are separate) | The evidence lists three possibilities and says no assumption should be made. `[Target-state decision required]` on how the BR-04 lost/stolen invariant is satisfied. | CS-02; RIM-05 |
| 3 | That replacement acceptance is a synchronous interaction available to the channel | Synchronous behaviour is established for the inquiry path and for "relevant existing operations" only; reusable replacement operations need further interface confirmation. | SRC-01 §3; CS-01 |
| 4 | That machine-consumable restriction outcomes or failure/status semantics exist in a form usable outside assisted servicing | Stated as not completely established or documented. `[Target-state decision required]` on how BR-03 outcomes are determined. | CS-03; CSG-004 |
| 5 | That "accepted" means produced or delivered, or that fulfillment status is available upstream | The evidence separates acceptance from asynchronous fulfillment and does not establish status visibility. | CON-04; CS-04 |
| 6 | That the existing authenticated session alone satisfies authentication/control expectations for replacement, or that it does not | Not established through current-state technical evidence; control functions determine their own conclusions. `[Target-state decision required]` once control applicability is known. | CS-05; SRC-18 |
| 7 | That Digital Banking currently has access to maintained address information, or that a replacement-specific address exists | No current Digital Banking interaction with Customer Profile Service is established; the current process establishes no independent replacement address. Address change is out of scope. | CON-03; CSG-001; CS-06 |
| 8 | That Digital Banking can act as a source of truth for card status or apply eligibility rules as authoritative channel logic | Stated current-state constraints. | CON-01; CON-02 |
| 9 | That existing Digital Banking operations, dashboards or support procedures cover digital replacement | None exist for this journey. `[Target-state decision required]` on operational support for the journey. | SRC-01 §6 |
| 10 | That the system leads named in the evidence pack are the designated application/engineering representatives for this solution assessment | The client records them as evidence sources and responsible system leads only. | SRC-08 |
| 11 | The identity or owner of the assisted card-servicing tooling | Not established. | CSG-003 |

## 11. History

- 2026-12-03: Created (first pass, New mode). Sources SRC-01 to SRC-24 registered; components CMP-01 to CMP-08 and interfaces IF-01 to IF-07 inventoried; RIM-01 to RIM-10; constraints CON-01 to CON-08; no assumptions; client gaps CS-01 to CS-06 recorded unchanged; workflow gaps CSG-001 to CSG-004 raised. Readiness outcome: Ready with material evidence gaps.
