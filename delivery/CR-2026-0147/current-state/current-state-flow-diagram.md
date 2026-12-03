# Current-State Flow Diagram (Working): CR-2026-0147

> Working artifact of the current-state-impact workflow. Shows the current state only. It is not
> a client-required solution diagram and shows no proposed component or interaction.

**Last updated:** 2026-12-03

There is no current end-to-end digital self-service replacement journey [Fact: SRC-01]. The two existing flows relevant to the change are shown: card information in Digital Banking, and assisted replacement servicing.

## Legend

- `actor`: a person or manual role named in the evidence. `participant`: an inventoried component ([current-state-components.md](current-state-components.md)).
- `->>` synchronous request; `-->>` response; `-)` asynchronous hand-off. Styles are drawn only where [current-state-interfaces.md](current-state-interfaces.md) records them from evidence.
- `Assisted:` prefix: a step performed by a person in the assisted-servicing process. Its arrow shows the step's direction, not an interface style.
- `Note ... GAP <id>`: part of the flow the evidence does not establish. Where an interface's style is not established, the step is shown as a note, not a message.
- `Note ... No current ...`: an absent capability, never drawn as a message.
- All keys are workflow keys, not client identifiers. CS-nn are client gap IDs.

## Diagram

### Flow A: Card information in Digital Banking

```mermaid
sequenceDiagram
    actor CUST as Customer
    participant CMP07 as CMP-07 Enterprise Identity Service
    participant CMP01 as CMP-01 Digital Banking Channel
    participant CMP02 as CMP-02 Digital Banking Experience API
    participant CMP03 as CMP-03 Card Servicing API
    participant CMP04 as CMP-04 Debit Card Management Platform

    CUST->>CMP01: Authenticates to Digital Banking
    Note over CMP07,CMP01: IF-07 ? CMP-07 authenticates the customer and CMP-01 receives identity and session context. Interaction style not established - GAP CSG-002
    CMP01->>CMP02: IF-01 Retrieve card information with customer context
    CMP02->>CMP03: IF-02 Card inquiry with customer context
    CMP03->>CMP04: IF-03 Retrieve authoritative card information
    CMP04-->>CMP03: Authoritative debit-card information
    CMP03-->>CMP02: Card information
    CMP02-->>CMP01: Card information
    CMP01-->>CUST: Presents the customer's debit cards
    Note over CMP01: Does not determine authoritative card status. On retrieval failure uses standard servicing-error behaviour, no reconstruction from cache - SRC-01
    Note over CMP01: No current debit-card replacement journey - SRC-01
    Note over CMP02: No current replacement operation - SRC-01
```

### Flow B: Existing assisted replacement servicing

```mermaid
sequenceDiagram
    actor CUST as Customer
    actor REP as Servicing representative
    participant CMP08 as CMP-08 Existing card-servicing tooling
    participant CMP04 as CMP-04 Debit Card Management Platform
    participant CMP06 as CMP-06 Customer Profile Service
    participant CMP05 as CMP-05 Card Fulfillment Service

    CUST->>REP: Assisted: contacts the bank or visits a branch to replace a card
    REP->>CMP08: Assisted: identify customer and card, establish replacement scenario
    REP->>CMP08: Assisted: apply existing servicing eligibility and restrictions
    Note over CMP04: Authoritative with established card-servicing processes for card status and servicing restrictions - SRC-01
    Note over CMP08,CMP04: IF-04 ? Assisted: initiate an eligible replacement through the existing enterprise servicing integration. Replacement scenario and servicing information move to CMP-04. Style not stated. Reuse outside assisted tooling not established - GAP CS-01. Tooling owner - GAP CSG-003
    alt Damaged card
        Note over CMP04: Existing card can remain active during the normal replacement period unless an applicable servicing condition requires different treatment - SRC-01
    else Lost or stolen card
        Note over CMP04: Existing card made unusable as part of accepting replacement - SRC-01
        Note over CMP04: GAP CS-02 - whether status change and replacement creation are one transaction, coordinated operations or separate actions is not established
    end
    Note over CMP06: IF-06 ? Existing servicing process obtains maintained delivery address, synchronous. Calling component not established - GAP CSG-001. Rules for unsuitable address incomplete - GAP CS-06
    CMP04-)CMP05: IF-05 Initiate physical replacement-card fulfillment, after acceptance
    Note over CMP05: Fulfillment continues outside the initiating interaction. Accepted is not produced or delivered - SRC-01. Upstream status visibility not established - GAP CS-04
```

## Element mapping

| Diagram element | Inventory key | Source |
|---|---|---|
| CUST | Customer (person; not a component) | SRC-01 §2; SRC-04 Business problem / opportunity |
| REP | Servicing representative (manual role; not a component) | SRC-01 §2 |
| CMP01 to CMP08 participants | CMP-01 to CMP-08 | SRC-01 §1 |
| Flow A: CUST → CMP01 authenticates | Evidence-stated step 1 | SRC-01 §2 |
| Flow A: IF-07 note | IF-07 | SRC-01 §2, §5 |
| Flow A: CMP01 → CMP02 and response | IF-01 | SRC-01 §2, §3 |
| Flow A: CMP02 → CMP03 and response | IF-02 | SRC-01 §2, §3 |
| Flow A: CMP03 → CMP04 and response | IF-03 | SRC-01 §2, §3 |
| Flow A: CMP01 → CUST presents cards | Evidence-stated step 5 | SRC-01 §2 |
| Flow B: CUST → REP | Evidence-stated: customer may need to contact the bank or visit a branch | SRC-04 Business problem / opportunity |
| Flow B: REP → CMP08 steps | Evidence-stated assisted steps 1 to 3 | SRC-01 §2 |
| Flow B: IF-04 note | IF-04 (assisted step 4) | SRC-01 §2, §3, §4 |
| Flow B: damaged / lost-stolen notes | CMP-04 current behaviour | SRC-01 §2; SRC-02 RD-11 |
| Flow B: IF-06 note | IF-06 (assisted step 5) | SRC-01 §2, §3, §4 |
| Flow B: CMP04 → CMP05 | IF-05 (assisted step 6) | SRC-01 §2, §3 |

## Gaps shown

| Gap ID | Where it appears | What is not established |
|---|---|---|
| CSG-002 | Flow A, IF-07 note | Identity interaction style and mechanism |
| CS-01 | Flow B, IF-04 note | Which replacement operations can be consumed outside assisted-servicing tooling |
| CSG-003 | Flow B, IF-04 note | Tooling system identity and owner |
| CS-02 | Flow B, lost/stolen branch | Transaction boundary between status change and replacement creation |
| CSG-001 | Flow B, IF-06 note | Which component calls Customer Profile Service |
| CS-06 | Flow B, IF-06 note | Rules when the customer says the maintained address is unsuitable |
| CS-04 | Flow B, fulfillment note | Fulfillment status visible to upstream consumers |

CS-03, CS-05 and CSG-004 concern outcome information and control sufficiency that neither current flow exercises digitally. They are shown on the [context diagram](current-state-context-diagram.md) and recorded in the inventories.

## Notes and current limitations

- No current end-to-end digital self-service replacement journey. [Fact: SRC-01]
- No debit-card replacement operation is exposed to the channel, and IF-02 does not expose the complete assisted replacement capability. [Fact: SRC-01] [Constraint: CON-06]
- The digital card-inquiry path is synchronous. [Fact: SRC-01]
- Identity context propagates to authorized downstream servicing interactions. [Fact: SRC-01]
- Existing servicing tooling can distinguish a request refused because of a servicing restriction from downstream fulfillment after acceptance. [Fact: SRC-01] Not drawn: the evidence does not describe the messages that carry this distinction.
- No Digital Banking operational dashboard or support procedure exists for digital replacement. [Fact: SRC-01]

## Sources

SRC-01, SRC-02, SRC-04, as registered in [current-state-assessment.md §2](current-state-assessment.md#2-source-and-evidence-register).

## History

- 2026-12-03: Created.
