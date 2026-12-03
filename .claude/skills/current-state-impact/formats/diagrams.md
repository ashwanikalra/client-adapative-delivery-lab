# Contract: current-state diagrams

Two files under `delivery/<CR-id>/current-state/`:

- `current-state-context-diagram.md`: current systems, boundaries and established integrations.
- `current-state-flow-diagram.md`: the existing runtime or servicing sequence relevant to the change, with significant data movement.

Both are Mermaid source in Markdown. Do not generate image files. These are **current-state working diagrams**. They are not the client's required solution diagrams, which show the proposed solution and belong to target-state design. Say so in each file.

## Drawing rules (both diagrams)

- **Inventory first.** Every node or participant is a `CMP-nn` entry or a person/manual role the evidence names. Every edge or message is an `IF-nn` entry, or an evidence-stated step in a current flow. Nothing else.
- **No future state.** No proposed components, new interactions, target boundaries or "to be" annotations. A capability the evidence says does not exist is stated as a note, never drawn as an edge or message.
- **Show uncertainty.** An element affected by an open gap is marked uncertain: a `?` in its label and the gap ID. Where a sequence is not fully established, show the known part and a note naming the gap; never fill in the unknown part.
- **Label styles only where established.** Synchronous or asynchronous appears only where the interface inventory records it from evidence.
- **Portable syntax.** Use only `flowchart` (with `subgraph`) and `sequenceDiagram` (with `participant`, `actor`, `Note`, `rect`, `opt`, `alt`). Use plain alphanumeric node IDs (for example `CMP01`) with quoted display labels. Avoid `;`, `#`, unquoted brackets or parentheses, and HTML other than `<br/>` in labels. Avoid beta diagram types and newer shape syntax.

## Structure (each file)

````markdown
# Current-State <Context | Flow> Diagram (Working): <CR-id>

> Working artifact of the current-state-impact workflow. Shows the current state only. It is not
> a client-required solution diagram and shows no proposed component or interaction.

**Last updated:** <YYYY-MM-DD>

## Legend
Node, line and note conventions used in this file, and that keys are workflow keys.

## Diagram
```mermaid
...
```

## Element mapping
| Diagram element | Inventory key | Source |

## Gaps shown
| Gap ID | Where it appears | What is not established |

## Notes and current limitations
Absent capabilities and other facts that must not be drawn as edges, each labelled and sourced.

## Sources
SRC references, with links to the assessment's source register.

## History
````

## Context diagram

`flowchart LR` (or `TB`).

- One node per in-scope component: `CMP01["Display name<br/>Owner as recorded"]`.
- `subgraph` only for boundaries the evidence establishes (ownership, system of record, channel boundary). Name it as the evidence does.
- Edges: established interface `A -->|"IF-01 · purpose · style"| B`; gap-affected interface drawn dotted `A -.->|"IF-04 ? · <gap ID>"| B`.
- Mark systems of record or authority only where the evidence states it.

## Flow diagram

`sequenceDiagram`. One diagram per existing flow relevant to the change (for example, an information flow and an assisted servicing flow), each under its own heading.

- `actor` for people and manual roles; `participant CMP01 as Display name` for components.
- Messages: `->>` synchronous request, `-->>` response, `-)` asynchronous hand-off. Prefix assisted or manual steps with `Assisted:` or `Manual:`.
- Significant data movement appears in the message text (what moves, not field lists).
- Uncertain step: `?` in the message text plus the gap ID. Unestablished portion: `Note over A,B: GAP <gap ID> - <what is not established>`.
- Absent capability: `Note over CMP01: No current <capability> - SRC-nn`, with no message.
