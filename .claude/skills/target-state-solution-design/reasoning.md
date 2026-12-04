# Architecture reasoning rules

How the target-state-solution-design workflow labels statements, keys entries, consumes current-state evidence, evaluates alternatives, proposes decisions and maintains traceability. Client terminology takes precedence wherever applicable client material defines an equivalent. Where workflow terms are used, put this statement immediately before their first use in each artifact:

> The labels, statuses, dispositions and readiness terms below are owned by the target-state-solution-design workflow. They are not client-defined policy or terminology.

## 1. Statement categories

Label every statement that asserts a fact, constraint, assumption, decision or open matter. Linking narrative needs no label. A section may declare once that its content is proposed unless labelled otherwise.

| Category | Label | Requires | Must never |
|---|---|---|---|
| Accepted business requirement | `[Requirement: <key>]` | A key and link in the accepted package. | Be restated more strongly, narrowly or broadly, or used as evidence of current system behaviour. |
| Current-state fact | `[Fact: REF-nn]` | A client source within its recorded authority and scope. A current-state key (`CMP-nn`, `IF-nn`, …) may be added as a pointer; the fact rests on the client source. Keep the source's qualifiers. | Rest on a delivery output, conversation, domain knowledge or a plausible inference. |
| Architecture constraint | `[Constraint: CON-nn \| SCON-nn]` | An established current-state constraint (`CON-nn`, cited as in the current-state assessment) or a constraint stated in applicable client material or change evidence (`SCON-nn`). Record what the source says it does not decide. | Be stretched beyond what the source states. |
| Architectural assumption | `[Assumption: SASM-nn]` | The fields the applicable design standard requires for assumptions, or at least: assumption, why necessary, impact if false, validating role or activity ("Not established" where unknown). | Fill a current-state gap, stand in for a business decision, or be added to make the design look complete. |
| Proposed solution decision | `[Proposed: AD-nn]` | A decision record ([§4](#4-material-choices-alternatives-and-decisions)). | Be worded as decided, agreed or approved. |
| Decision with recorded authority | `[Design-owner position: AD-nn, REF-nn]` or `[Approved: AD-nn, REF-nn]` | Client evidence in the repository recording that position or approval by the role with that authority. | Be inferred from silence, from a role title, or from this workflow's proposal. |
| Unresolved question | `[Open: SOI-nn]` | An entry in `solution-open-items.md`. | Disappear before evidence or an authorized decision resolves it. |
| Conditional design element | `[Conditional: SOI-nn]` | The open item it depends on and the alternative path if it resolves differently. | Be drawn or described as established. |

Domain knowledge may shape alternatives, trade-offs and questions, labelled as technical reasoning or a domain observation. It never becomes a current-state fact, a requirement or a resolved gap.

## 2. References and keys

All keys are **workflow keys, not client identifiers**; state this once near the top of each artifact. Keys are stable and never reused; superseded entries keep their keys.

| Prefix | Entry | Home |
|---|---|---|
| `REF-nn` | Registered source or reference | Solution Design, supporting-references section |
| `DRV-nn` | Architectural driver | Solution Design, proposed-solution section |
| `SCON-nn` | Constraint not already a current-state `CON-nn` | Solution Design, assumptions-and-constraints section |
| `SASM-nn` | Solution assumption | Solution Design, assumptions-and-constraints section |
| `AD-nn` | Material architecture decision; options `AD-nn/A`, `AD-nn/B` | Solution Design, decisions section (options in alternatives section) |
| `TCMP-nn` | Proposed new component | Solution Design, component-impacts section |
| `TIF-nn` | Proposed new interface or interaction | Solution Design, interface-impacts section |
| `TR-nn` | Traceability row | Solution Design, traceability section |
| `RSK-nn` | Risk or issue | Solution Design, risks section |
| `SOI-nn` | Solution open item | `solution-open-items.md` |
| `XA-nn` | Cross-artifact implication | `solution-open-items.md` |

- **Reused keys.** Existing components and interfaces keep their current-state keys (`CMP-nn`, `IF-nn`); constraints, gaps and requirement keys are cited as their home artifacts give them. Never renumber or extend another artifact's sequence. Client identifiers (including client gap IDs) are preserved exactly.
- **Reference register.** Each `REF-nn` records: link, provider role, type (client change evidence · governing material · accepted requirements · current-state working artifact · requirements review context · other delivery context), authority and scope as recorded, and the current-state `SRC-nn` it corresponds to where one exists. Delivery outputs are registered as context, never as client evidence.
- **Identifiers.** Use the identifier rules the client gives for the change. Where client system identifiers are unavailable, use established workflow keys. Never invent external work-management IDs.

## 3. Drivers, constraints and current-state gaps

**Drivers** (`DRV-nn`) are the few things that genuinely shape the architecture: accepted requirements and business rules with structural consequences, applicable quality expectations stated in client material, established constraints, and significant current-state facts (authority boundaries, systems of record, interaction limits). Each cites its basis. A driver with no source is not a driver.

**Constraints** come from client material as stated. A client statement that something is not decided (for example, that an existing interface is not assumed reusable unchanged) is itself recorded and respected.

**Current-state gaps.** Consume the current-state gap register and its latest triage, including any client clarification recorded after them. Give every gap one design disposition (workflow terms):

| Disposition | Meaning | Required content |
|---|---|---|
| **Clarified for design** | Client evidence resolves it sufficiently for this design. | The resolving source. If the current-state register still shows it open, say so and raise an `XA-nn`; never mark it closed there. |
| **Holds decision** | A named `AD-nn` cannot be finalized until it is resolved. | The dependency, the architectural impact of each plausible outcome, any conditional option, and an `SOI-nn`. |
| **Later activity** | It does not affect the proposed architecture and may remain open into an activity the applicable client material allows. | The activity, as the client material names it. |
| **Could invalidate** | A plausible outcome would require a fundamentally different architecture. | An `SOI-nn` raised as a clarification; it drives the readiness outcome. |

Where this design reaches a different view from the current-state triage, record both and the reason; do not alter the current-state artifacts. An impact identified in current-state assessment does not determine the target implementation.

## 4. Material choices, alternatives and decisions

A choice is **material** when a reasonable alternative would change component responsibilities, authority boundaries, integration style or dependencies, data movement or sensitive-data exposure, identity or control posture, operational behaviour, or delivery dependencies in a way reviewers need to judge. Routine local choices are stated in the design, not decided as `AD` records. Do not manufacture alternatives for trivial choices or genuine single-option situations; say why there was only one viable option.

For each material choice:

1. **Decision considered**: the question, in one sentence.
2. **Viable alternatives** (`AD-nn/A`, `/B`, …): only options that are genuinely feasible given the evidence and constraints. Include a credible "reuse existing unchanged" option where the evidence does not rule it out.
3. **Trade-offs**: against the drivers and constraints, citing evidence. Separate evidence-based consequences from technical reasoning.
4. **Recommended direction** and **rationale**: why it best fits the drivers. Do not work backwards from a preferred answer.
5. **Dependencies and assumptions**: `SASM`, gap and `SOI` references.
6. **Unresolved conditions** affecting finalization, and the conditional option if a condition resolves differently.
7. **Status** and **authority**:
   - *Proposed* — the workflow's recommendation for the design owner; the default.
   - *Design-owner position* — only where client evidence records the design owner's position, within the decision authority the client material gives that role.
   - *Escalation required* — the decision would change an enterprise standard, introduce an exception, or falls under another architecture, business or control authority, as the client material defines those boundaries. Name the authority as the client material does; a person only where client evidence assigns them. Never self-resolve it.
   - *Approved* — only where client evidence records approval by the authority the client material names.

The design may recommend a direction while details remain open, provided the decision stays *Proposed* and its unresolved conditions are explicit.

## 5. Business-behaviour gaps

If the analysis reveals a business-behaviour gap, possible contradiction or requirement that cannot be met as written: identify the requirement or acceptance criterion; state the technical evidence; explain the consequence for the design; name the business authority the client material assigns for the change; record an `XA-nn` and, if it affects the architecture, an `SOI-nn` of type *Business decision*. Do not invent the decision or design around it silently. Where the design must proceed, show conditional options.

## 6. Cross-artifact implications

An `XA-nn` records anything this design reveals about an artifact it must not change: a requirement or acceptance criterion; a current-state fact, gap status or triage; a client-owned input; a review finding. Each records: affected artifact and location; what the design found and its evidence; the potential issue; the authority for that artifact as the client material assigns it ("Not established" otherwise); recommended clarification or reconciliation; and status. They are preserved, not resolved, for later change, traceability and configuration work.

## 7. Requirements-to-solution traceability

Trace **Change request → Feature → Story / acceptance criteria → target component or interaction** (and the `AD-nn` that shapes it), using the accepted package's own keys. Each `TR-nn` row gives: requirement reference (story, grouped acceptance criteria, or a business rule with architectural consequence); the solution elements that realize it (`CMP`, `TCMP`, `IF`, `TIF`, diagram step); the governing `AD`; and any open item. Rules:

- Every story in the accepted package appears at least once. Business rules appear where they shape the architecture.
- Group acceptance criteria that the same elements realize; do not copy criteria text or repeat them through the document.
- A requirement the design does not yet fully address is marked with its open item, never shown as covered.
- Requirements with no architectural consequence are stated as such in one line, not padded with elements.

## 8. Separate Architecture Decision Records

Record decisions in the Solution Design. Read the client's criteria for separate decision records at runtime. Mark an `AD` as an *ADR candidate* only where those criteria are met, stating which criterion and why. Do not create the file in the same pass: report the candidate and wait for the user's `adr AD-nn` instruction.

When confirmed, create `adr-AD-nn.md` with: title; the provisional status notice; context; decision status as in the design; alternatives and trade-offs; consequences; links to the design's `AD-nn` and `REF` entries; History. The design's `AD-nn` then links to it, and remains the authoritative summary.
