# Contract: target-state diagrams

Two files under `delivery/<CR-id>/solution-design/`, Mermaid source in Markdown. No image files.

- `target-context-diagram.md`: target context and component view — the capability, the participating existing and proposed components, external boundaries and the integrations between them.
- `target-interaction-diagram.md`: target runtime interactions and significant data flows for the journeys the change introduces or alters.

## Required diagram set

Read the applicable template and the change folder for the client's diagram requirements, including any minimum stated for this change. Map each required diagram to one of the two files and record the mapping and its source in each file and in the design. If the client requires a view these two files do not cover, add it as a further diagram in the closer file and say so. If the client states no minimum for the change, use these two as the workflow default and say the client minimum is not established.

## Drawing rules

- **Design first.** Every node or participant is a design entry (`CMP`, `TCMP`) or a person or role the evidence names. Every edge or message is an `IF`/`TIF` entry or a step the design describes. Nothing appears that the design does not contain, and nothing the design proposes is missing.
- **Show status in text, not colour alone.** Each component label carries its impact: *Reused unchanged*, *Modified*, *New (proposed)*, *Unresolved*. Each interaction carries one of: *Existing* (established current-state interaction, reused), *Proposed* (new or enhanced), *Conditional SOI-nn* (depends on an open item).
- **Never present a proposed or conditional interaction as current fact.** Established interactions cite their current-state key; proposed ones their `TIF` or `AD`.
- **Styles only where established or decided.** Synchronous or asynchronous appears only where current-state evidence records it or an `AD` proposes it (say which).
- **Show alternatives where unresolved.** Where a decision holds open between options, draw the recommended path and mark it conditional, or show the options in `alt` blocks; never pick silently.
- **Portable syntax.** Only `flowchart` (with `subgraph`, `classDef`, `class`) and `sequenceDiagram` (with `participant`, `actor`, `Note`, `rect`, `opt`, `alt`). Plain alphanumeric node IDs with quoted labels. Avoid `;`, `#`, unquoted brackets or parentheses, and HTML other than `<br/>` in labels. No beta diagram types or newer shape syntax.

### Context diagram

`flowchart LR` (or `TB`).

- Node: `CMP01["CMP-01 · Name<br/>Reused unchanged"]`; new: `TCMP01["TCMP-01 · Name<br/>New (proposed)"]`.
- `classDef` per impact (for example `reused`, `modified`, `proposed`, `unresolved`) with a dashed stroke for unresolved; apply with `class`.
- Edges: existing `A -->|"IF-01 · Existing · purpose"| B`; proposed `A ==>|"TIF-01 · Proposed · purpose"| B`; conditional `A -.->|"TIF-02 · Conditional SOI-03"| B`.
- `subgraph` only for boundaries the evidence or design establishes (ownership, channel, system of record, external party), named as the evidence names them.

### Interaction diagram

`sequenceDiagram`, one per journey the change introduces or alters, each under its own heading.

- `actor` for people and roles; `participant CMP01 as CMP-01 Name - Modified`.
- Messages: `->>` request, `-->>` response, `-)` asynchronous hand-off. Prefix text with `Existing:`, `Proposed:` or `Conditional SOI-nn:`.
- Data movement in message text (what moves, not fields). Sensitive data noted where the design identifies it.
- Conditional segments in `opt Conditional SOI-nn` or `alt` blocks; unresolved behaviour as `Note over A,B: Open SOI-nn - <what is not decided>`.

## File structure

````markdown
# Target <Context | Interaction> Diagram (Provisional): <CR-id>

> Provisional target-state diagram from the target-state-solution-design workflow. Shows a proposed
> solution that is not reviewed or approved. Agrees with [solution-design.md](solution-design.md).

**Client diagram requirement met:** <required view and source> | Workflow default; client minimum not established
**Last updated:** <YYYY-MM-DD>

## Legend
Node, line, label and note conventions; keys are workflow keys.

## Diagram
```mermaid
...
```

## Element mapping
| Diagram element | Design key | Impact or interaction status | Governing AD / source |

## Conditional and unresolved elements
| Element | Open item | What changes if it resolves differently |

## History
````
