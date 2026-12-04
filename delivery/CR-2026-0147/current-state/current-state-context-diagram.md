# Current-State Context Diagram (Working): CR-2026-0147

> Working artifact of the current-state-impact workflow. Shows the current state only. It is not
> a client-required solution diagram and shows no proposed component or interaction.

**Last updated:** 2026-12-04

The client's minimum diagram set for CR-2026-0147 (a solution context diagram and a solution interaction/data-flow diagram, [SRC-07](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-start.md#required-architecture-diagrams)) belongs to target-state design. This diagram is current-state input to it, not one of them.

## Legend

- Rectangles are current components, labelled with the inventory key, name and owner as recorded ([current-state-components.md](current-state-components.md)). Rounded nodes are people or manual roles named in the evidence.
- Solid arrow with an `IF-nn` label: established current interface ([current-state-interfaces.md](current-state-interfaces.md)), with purpose and interaction style where the evidence records it.
- Dotted arrow with `?` and a gap ID: an established interface that an open gap affects (for example its style, reusability or status visibility).
- Solid arrow without an `IF-nn` label: an evidence-stated step by a person, not an inventoried interface.
- `?` in a node label: an open gap affects that component.
- All keys (CMP, IF, CSG, SRC) are workflow keys, not client identifiers. CS-nn are client gap IDs.
- No subgraphs are drawn: the evidence establishes owners per component but no wider boundary grouping them.

## Diagram

```mermaid
flowchart LR
    CUST("Customer<br/>existing personal-banking customer")
    REP("Servicing representative")
    CMP07["CMP-07 Enterprise Identity Service<br/>Identity and Access Engineering<br/>? CS-05"]
    CMP01["CMP-01 Digital Banking Channel<br/>Digital Banking Engineering<br/>no replacement journey today"]
    CMP02["CMP-02 Digital Banking Experience API<br/>Digital Banking Services<br/>no replacement operation today"]
    CMP03["CMP-03 Card Servicing API<br/>Card Technology<br/>? CS-01"]
    CMP04["CMP-04 Debit Card Management Platform<br/>Card Platforms<br/>System of record: card lifecycle and status<br/>? CS-02"]
    CMP05["CMP-05 Card Fulfillment Service<br/>Card Operations Technology"]
    CMP06["CMP-06 Customer Profile Service<br/>Customer Platforms<br/>Authoritative: maintained mailing address<br/>used by servicing via IF-06 ? CSG-001"]
    CMP08["CMP-08 Existing card-servicing tooling<br/>assisted-servicing application, unnamed<br/>owner not established ? CSG-003"]

    CUST -->|"authenticates, views cards"| CMP01
    CMP07 -.->|"IF-07 ? · identity and session context · style not established · CSG-002"| CMP01
    CMP01 -->|"IF-01 · card and servicing information · synchronous request/response"| CMP02
    CMP02 -.->|"IF-02 ? · card inquiry, supported servicing, no approved replacement access · synchronous · CS-01, CS-05, CSG-004"| CMP03
    CMP03 -.->|"IF-03 ? · authoritative card information, supported servicing, replacement operations · synchronous for relevant existing operations · CS-01, CS-02, CS-03, CSG-004"| CMP04
    CUST -->|"Assisted: contacts the bank or visits a branch"| REP
    REP -->|"Assisted: uses tooling"| CMP08
    CMP08 -.->|"IF-08 ? · replacement operations, approved servicing consumer · style not stated · CS-01, CSG-004"| CMP03
    CMP04 -.->|"IF-05 ? · fulfillment initiation · asynchronous · CS-04"| CMP05
```

## Element mapping

| Diagram element | Inventory key | Source |
|---|---|---|
| CUST | Customer (person; not a component) | SRC-01 §2; SRC-04 Business problem / opportunity, Affected customer/channel |
| REP | Servicing representative (manual role; not a component) | SRC-01 §2 |
| CMP01 to CMP08 | CMP-01 to CMP-08 | SRC-01 §1, §2, §3 |
| CMP07 → CMP01 | IF-07 | SRC-01 §4, §5 |
| CMP01 → CMP02 | IF-01 | SRC-01 §3 |
| CMP02 → CMP03 | IF-02 | SRC-01 §3; SRC-26 SOI-01, SOI-02 |
| CMP03 → CMP04 | IF-03 | SRC-01 §3 |
| CMP08 → CMP03 | IF-08 | SRC-01 §3; SRC-25 §1, Follow-up confirmations |
| CMP04 → CMP05 | IF-05 | SRC-01 §3 |
| CMP06 label "used by servicing via IF-06" | IF-06 (source end not an inventoried component, so not drawn as an edge) | SRC-01 §3 |
| CUST → CMP01 | Evidence-stated step: customer authenticates and is presented card information | SRC-01 §2 |
| CUST → REP | Evidence-stated step: customer may need to contact the bank or visit a branch | SRC-04 Business problem / opportunity |
| REP → CMP08 | Evidence-stated step: representative uses existing card-servicing tooling | SRC-01 §2 |

## Gaps shown

| Gap ID | Where it appears | What is not established |
|---|---|---|
| CS-01 | CMP03 label; IF-02, IF-03, IF-08 edges | Detailed consumer contract and authorization changes for consumers other than assisted-servicing applications |
| CS-02 | CMP04 label; IF-03 edge | Detailed lost/stolen recovery and intermediate-status semantics; how exception cases are referred to Card Servicing Operations |
| CS-03 | IF-03 edge | Machine-consumable restriction response information |
| CS-04 | IF-05 edge | Fulfillment status visible to upstream consumers |
| CS-05 | CMP07 label; IF-02 edge | Formal authentication, authorization, audit, security and privacy determinations, including authorization conditions for a digital consumer |
| CSG-001 | CMP06 label | Which component calls Customer Profile Service; any current Digital Banking path to it |
| CSG-002 | IF-07 edge | Identity interaction style and mechanism |
| CSG-003 | CMP08 label | Application identity and owner |
| CSG-004 | IF-02, IF-03, IF-08 edges | Detailed digital-consumer outcome contract, permitted information, reconciliation and uncertain-outcome handling |

CS-06 is not drawn: it concerns servicing rules, not a component or interaction. It is recorded in the inventories and the assessment. CSG-005 is resolved (assessment §8).

## Notes and current limitations

- No current debit-card replacement journey in the Digital Banking Channel, and no replacement operation in the Experience API. [Fact: SRC-01] Not drawn as an edge.
- There is no existing digital replacement interface exposed to Digital Banking; assisted replacement capability does not establish one. [Constraint: CON-06]
- Access to replacement operations is restricted to specifically approved servicing consumers; the Experience API has card-inquiry access but no approved access to replacement operations. [Constraint: CON-09] [Fact: SRC-25] The IF-02 label records this limitation; no replacement edge is drawn from CMP02.
- The replacement operations assume servicing context supplied by the assisted-servicing application, which is not identical to Digital Banking's authenticated customer context. [Fact: SRC-25] That context includes servicing authorization context, which the digital session does not by itself establish. [Fact: SRC-26]
- The outcome categories can be made available to an appropriately authorized digital consumer through the servicing interface; no such digital consumer exists today, so nothing is drawn. [Fact: SRC-26]
- Exception cases from the assisted process are referred to Card Servicing Operations, an operational team rather than an inventoried component. Shown in the [flow diagram](current-state-flow-diagram.md), not here. [Fact: SRC-26]
- Current channel behaviour does not directly integrate with Debit Card Management Platform. [Constraint: CON-05] No edge is drawn between CMP01 and CMP04.
- No current interaction between CMP01 or CMP02 and Customer Profile Service is established. [Gap: CSG-001] No edge is drawn.
- Digital Banking holds no authoritative copy of card status, eligibility or fulfillment status. [Fact: SRC-01]

## Sources

SRC-01, SRC-04, SRC-07, SRC-25, SRC-26, as registered in [current-state-assessment.md §2](current-state-assessment.md#2-source-and-evidence-register).

## History

- 2026-12-03: Created.
- 2026-12-03 (Resume pass): the IF-04 edge CMP08 → CMP04 is replaced by the IF-08 edge CMP08 → CMP03, because the Client Delivery Lead confirms that the assisted path runs through Card Servicing API (SRC-25). The IF-02, IF-03 and CMP08 labels, gap descriptions and notes are updated from SRC-25.
  - *Superseded:* `CMP08 -.->|"IF-04 ? · replacement for assisted servicing · existing enterprise servicing integration · CS-01"| CMP04`; `CMP02 -.->|"IF-02 ? · card inquiry, supported servicing · synchronous · CS-01"| CMP03`; CS-01 description "Which replacement operations can be consumed outside assisted-servicing tooling"; CS-02 description "Lost/stolen status change vs replacement creation transaction boundary"; CSG-004 description "Failure/status semantics of replacement interfaces for reuse outside assisted servicing".
- 2026-12-04 (third Resume pass): IF-02 edge label adds CS-05 and CSG-004 to match the inventory. Gap descriptions for CS-01, CS-02, CS-05 and CSG-004 updated from SRC-26. Notes added for servicing authorization context, digital availability of outcome categories and the referral to Card Servicing Operations. No node or edge added or removed.
  - *Superseded:* `CMP02 -.->|"IF-02 ? · card inquiry, supported servicing, no approved replacement access · synchronous · CS-01"| CMP03`; CS-01 description "Servicing context the replacement operations assume; detailed interface enhancement scope"; CS-02 description "Detailed lost/stolen recovery and intermediate-status semantics"; CS-05 row "CMP07 label | Formal scenario-specific authentication, security and privacy applicability"; CSG-004 row "IF-03, IF-08 edges | Digital-consumer outcome exposure, customer-guidance implications, reconciliation for uncertain technical outcomes, recovery semantics"; "CS-06 and CSG-005 are not drawn: they concern servicing rules and requirements treatment, not a component or interaction." (cause: SRC-26; CSG-005 resolved).
