# Evidence, impact and key classification

This file defines how the current-state-impact workflow labels statements, judges sources, classifies impact and keys its entries. Client terminology takes precedence wherever applicable client material defines an equivalent. Where these workflow terms are used, put this statement immediately before their first use in each artifact:

> The classification, impact, confidence and readiness terms below are owned by the current-state-impact workflow. They are not client-defined policy or terminology.

## 1. Statement categories

Every substantive statement in an owned artifact carries exactly one label. Keep the categories distinct; never let one stand in for another.

| Category | Label | Requires | Must never |
|---|---|---|---|
| Confirmed current-state fact | `[Fact: SRC-nn]` | An authoritative source, within its recorded scope ([§2](#2-source-authority)). Keep the source's qualifiers ("expected", "requires confirmation", "not established"). | Rest on requirements, review reports, workflow outputs, recorder's notes, conversation or domain knowledge. |
| Established constraint | `[Constraint: CON-nn]` | A current-state fact the client evidence states as a constraint. Record it as stated, including any client statement of what it does not decide. | Be stretched into a target-state rule the evidence does not state. |
| Accepted business requirement | `[Requirement: <key>]` | A key and link in the accepted requirements package. | Be used as evidence of how a system behaves today. |
| Architectural assumption | `[Assumption: ASM-nn]` | The assumption; why it is necessary; impact if false; expected validation source or activity, or "Not established". | Fill or close a gap, replace a client-identified gap, or be introduced to make the analysis look complete. Most current-state unknowns are gaps, not assumptions. |
| Impact hypothesis | `[Hypothesis: RIM-nn]` | A requirements-to-impact row stating the basis and what it depends on. | Be presented as confirmed because it is likely. |
| Current-state evidence gap | `[Gap: <client ID> \| CSG-nnn]` | A register entry in the assessment. | Disappear before authoritative evidence resolves it. |
| Target-state decision required | `[Target-state decision required]` | A statement that the matter must be decided in target-state design. | Contain the decision, a preferred option or a recommended pattern. |

Domain observations may prompt a gap or an evidence question, labelled as a domain observation. They are never facts, impacts or assumptions.

## 2. Source authority

Read the applicable client rule on current-state evidence at runtime (for example, which kinds of information or people are authoritative for existing systems). Then:

- **Authoritative current-state technical evidence** is client-provided material in the change folder that describes existing systems from a source the applicable client rule treats as authoritative. Record its authority and scope **as the source itself records them**: which systems or matters, confirmed by which roles, using which kinds of evidence.
- **Authority is scoped.** A source is authoritative only for what it records authority over: an application lead for their own system, an SME within their established responsibility, a business owner for business intent. A business-servicing SME does not establish technical transaction boundaries; an interface specification does not establish business rules.
- **Not client evidence:** delivery outputs (requirements package, readiness assessments, review reports and trackers, intake outputs, this skill's artifacts), annotations the client material marks as not part of the client evidence (for example recorder's or editor's notes), conversation content, and external systems. Use them as context or pointers only.
- **The accepted requirements** are authoritative for business intent only.
- **Gaps in the evidence's own provenance** (missing author or date, an unlisted source for a component) are recorded as the client material records them. If the client has recorded a decision about them (for example, accepting the evidence as authoritative despite them), cite that decision; do not reopen it.
- **Conflicting sources** become a workflow gap. Do not choose between them.

## 3. Impact classification

Classify each component, interface and dependency with exactly one value, unless applicable client guidance defines alternatives:

| Classification | Meaning |
|---|---|
| **Confirmed impact** | The accepted requirements or authoritative current-state evidence establish that the item will need consideration or change. |
| **Potential impact** | The item may be affected, but the actual impact depends on a target-state decision or unresolved evidence. |
| **No material impact established** | The available evidence does not establish a material impact. This is not proof that no impact exists. |
| **Insufficient evidence** | The evidence is inadequate to make even a reasonable classification. |

Rules:

- Every classification states its basis and source. *Confirmed* names the requirement or evidence that establishes it and whether it establishes consideration or change.
- *Potential* names the gap or `[Target-state decision required]` it depends on.
- *Insufficient evidence* names the gap.
- Never promote *Potential* to *Confirmed* because it seems likely, or because target-state design would probably need it.
- Describe the impact as the need the requirement creates against current behaviour, never as the change to be made. Write "the accepted requirement needs X; no current X exists here", not "add an X operation".

## 4. Requirements-to-impact mapping

One row per material requirement or required behaviour in the accepted package, by its own keys. Each row (`RIM-nn`) gives:

- requirement or behaviour reference (key and link);
- current component or interface likely involved (inventory keys);
- supporting current-state evidence (`SRC-nn`);
- confirmed impact or impact hypothesis, labelled as one or the other;
- confidence;
- relevant gap IDs, or "None".

"Likely involved" means the evidence connects the requirement to that current component or interface. It does not mean the target design will use it. The mapping shows where target-state assessment must focus; it decides nothing.

## 5. Confidence

| Confidence | Supported when |
|---|---|
| **High** | Stated directly by an authoritative source within its scope, unqualified, and not contradicted. |
| **Medium** | Stated by an authoritative source but qualified, or a direct combination of High facts with no inference beyond them. |
| **Low** | Rests on partial evidence, an assumption, or a matter with an open gap. |

## 6. Workflow keys

All keys are **workflow keys, not client identifiers**. State this once near the top of each artifact. Keys are stable and never reused; superseded entries keep their keys.

| Prefix | Entry | Home |
|---|---|---|
| `SRC-nn` | Registered source | Assessment §2 |
| `CMP-nn` | Component | Components inventory |
| `IF-nn` | Interface | Interfaces inventory |
| `CON-nn` | Established constraint | Assessment §6 |
| `ASM-nn` | Architectural assumption | Assessment §7 |
| `RIM-nn` | Requirements-to-impact row | Assessment §5 |
| `CSG-nnn` | Workflow-identified evidence gap | Assessment §8 |
| `EQ-nn` | Evidence question | Readiness §6 |

- **Client gap IDs** (whatever their form) are preserved exactly, with their client wording referenced by link. Never extend a client's sequence for a workflow-found gap; use `CSG-nnn` and label its origin *Workflow*.
- If a client identifier in the change uses a prefix that collides with a workflow prefix, note the collision in the assessment and keep the two visibly distinct.
- A workflow key never appears as a client system name or identifier. Component and interface names are the names the evidence uses.
