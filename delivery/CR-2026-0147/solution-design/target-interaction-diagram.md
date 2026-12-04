# Target Interaction Diagram (Provisional): CR-2026-0147

> Provisional target-state diagram from the target-state-solution-design workflow. Shows a proposed
> solution that is not reviewed or approved. Agrees with [solution-design.md](solution-design.md).

**Client diagram requirement met:** Solution interaction/data-flow diagram, which "shows significant runtime interactions and relevant information movement for the replacement journey" ([solution-assessment-start.md — Required architecture diagrams](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-start.md#required-architecture-diagrams), Client Delivery Lead, stated for CR-2026-0147)
**Last updated:** 2026-12-03

> The labels, statuses, dispositions and readiness terms below are owned by the target-state-solution-design workflow. They are not client-defined policy or terminology.

## Legend

- Keys are workflow keys, not client identifiers. Participant labels carry each component's impact.
- Message prefixes: `Existing:` is an established interaction that is reused; `Proposed:` is new or enhanced; `Conditional SOI-nn:` depends on an open item.
- `->>` is a request, `-->>` a response and `-)` an asynchronous hand-off. Synchronous request/response is shown for replacement operations only because AD-04/A proposes it, conditional on SOI-01. The current-state evidence does not state the style for those operations.
- Message text names the information that moves, not fields. Sensitive data is marked *sensitive*.
- `Note … Open SOI-nn` marks behaviour that is not decided.
- J1 and J2 correspond to [solution-design.md §7.2](solution-design.md#72-target-behaviour-end-to-end).

## Diagram

### J1 — Start, eligibility and review

```mermaid
sequenceDiagram
    actor CUST as Customer
    participant CMP07 as CMP-07 Enterprise Identity Service - Unresolved
    participant CMP01 as CMP-01 Digital Banking Channel - Modified
    participant CMP02 as CMP-02 Digital Banking Experience API - Modified
    participant CMP03 as CMP-03 Card Servicing API - Modified
    participant CMP04 as CMP-04 Debit Card Management Platform - Reused unchanged
    participant CMP06 as CMP-06 Customer Profile Service - Reused unchanged

    CMP07-->>CMP01: Existing: IF-07 authenticated identity and session context - sensitive
    CUST->>CMP01: Proposed: start replacement journey
    CMP01->>CMP02: Existing: IF-01 request customer debit cards
    CMP02->>CMP03: Existing: IF-02 card inquiry with customer context
    CMP03->>CMP04: Existing: IF-03 card inquiry
    CMP04-->>CMP03: Existing: authoritative card information
    CMP03-->>CMP02: Existing: card information
    CMP02-->>CMP01: Existing: customer debit cards for selection
    CUST->>CMP01: Proposed: select card and reason - damaged, lost or stolen
    CMP01->>CMP02: Proposed: IF-01 eligibility request for card and reason - AD-03
    CMP02->>CMP03: Conditional SOI-01: IF-02 eligibility assessment with customer identity and servicing context - AD-01
    CMP03->>CMP04: Conditional SOI-01: IF-03 replacement eligibility assessment
    CMP04-->>CMP03: Existing: eligibility outcome category
    CMP03-->>CMP02: Conditional SOI-01: digital-consumer outcome
    Note over CMP02,CMP03: Open SOI-02 - outcome information available to a digital consumer, and whether a damaged-card servicing condition can be indicated
    alt Eligible
        CMP02->>CMP06: Conditional SOI-05: TIF-01 read maintained address - AD-07
        CMP06-->>CMP02: Conditional SOI-05: maintained mailing address - sensitive
        CMP02-->>CMP01: Proposed: eligible, existing-card treatment for reason, delivery destination
        CMP01-->>CUST: Proposed: review - card, reason, existing-card treatment, delivery destination
    else Eligibility restriction or validation failure
        CMP02-->>CMP01: Proposed: customer-safe outcome - cannot be completed digitally - AD-02
        CMP01-->>CUST: Proposed: not completed digitally, guidance to assisted servicing - channel open RD-15
    end
```

### J2 — Submission and outcome

```mermaid
sequenceDiagram
    actor CUST as Customer
    participant CMP07 as CMP-07 Enterprise Identity Service - Unresolved
    participant CMP01 as CMP-01 Digital Banking Channel - Modified
    participant CMP02 as CMP-02 Digital Banking Experience API - Modified
    participant CMP03 as CMP-03 Card Servicing API - Modified
    participant CMP04 as CMP-04 Debit Card Management Platform - Reused unchanged
    participant CMP05 as CMP-05 Card Fulfillment Service - Reused unchanged

    opt Conditional SOI-04 - lost or stolen, or as formal assessment requires
        CMP01->>CMP07: Conditional SOI-04: TIF-02 additional customer verification - AD-06
        CMP07-->>CMP01: Conditional SOI-04: verification result
    end
    CUST->>CMP01: Proposed: confirm request
    CMP01->>CMP02: Proposed: IF-01 submit replacement for card and reason
    CMP02->>CMP03: Conditional SOI-01: IF-02 damaged or lost-stolen replacement with customer identity and servicing context - AD-01
    CMP03->>CMP04: Conditional SOI-01: IF-03 replacement operation
    Note over CMP04: Existing: re-evaluates servicing conditions - SASM-01. Lost-stolen - card made unusable before Accepted
    alt Accepted
        CMP04-->>CMP03: Existing: Accepted
        CMP04-)CMP05: Existing: IF-05 fulfillment initiation, asynchronous
        CMP03-->>CMP02: Conditional SOI-01: Accepted
        CMP02-->>CMP01: Proposed: successfully submitted - AD-04
        CMP01-->>CUST: Proposed: confirmation - card, reason, existing-card status, delivery destination
    else Eligibility restriction or validation failure
        CMP04-->>CMP03: Existing: outcome category
        CMP03-->>CMP02: Conditional SOI-01: digital-consumer outcome
        CMP02-->>CMP01: Proposed: cannot be completed digitally, staff information withheld - AD-02
        CMP01-->>CUST: Proposed: not completed digitally, guidance to assisted servicing
    else Technical failure or no response
        CMP04-->>CMP03: Existing: Technical failure
        CMP03-->>CMP02: Conditional SOI-01: Technical failure
        opt Conditional SOI-02 - AD-04/C, only if inquiry can establish the final state
            CMP02->>CMP03: Conditional SOI-02: IF-02 replacement request inquiry
            CMP03-->>CMP02: Conditional SOI-02: processing state
        end
        CMP02-->>CMP01: Proposed: cannot be completed digitally - not submitted - AD-04
        CMP01-->>CUST: Proposed: not completed digitally, guidance to assisted servicing
    end
    Note over CMP01,CMP02: Lost-stolen and not Accepted - never shown as still usable, guidance enables prompt assisted service - AD-05
    Note over CMP01,CMP04: Open SOI-03 - what the customer is told about the existing card. Open SOI-02 - whether a partial failure reaches operational follow-up without the assisted application
```

## Element mapping

| Diagram element | Design key | Impact or interaction status | Governing AD / source |
|---|---|---|---|
| Customer | Role named in the requirements | Person | — |
| CMP01 to CMP07 participants | CMP-01 to CMP-07 | As labelled (design §9) | Design §9 |
| J1 identity context | IF-07 | Existing | Current state |
| J1 card list (IF-01 → IF-03 and back) | IF-01, IF-02, IF-03 | Existing | Current state |
| J1 eligibility request | IF-01 (enhanced) | Proposed | AD-03 |
| J1 eligibility assessment | IF-02 (enhanced), IF-03 | Conditional SOI-01 | AD-01, AD-03 |
| J1 address read | TIF-01 | Conditional SOI-05 | AD-07 |
| J1 review and guidance responses | Design §7.2 J1.5–J1.7 | Proposed | AD-02, AD-03 |
| J2 verification | TIF-02 | Conditional SOI-04 | AD-06 |
| J2 submission | IF-01 (enhanced), IF-02 (enhanced), IF-03 | Proposed / Conditional SOI-01 | AD-01, AD-04 |
| J2 platform re-evaluation note | Design §7.2 J2.2 | Existing platform behaviour; reliance on it is an assumption | SASM-01; [REF-13](solution-design.md#22-supporting-references) §2 |
| J2 fulfillment | IF-05 | Existing | Current state |
| J2 outcome branches | Design §7.2 J2.3–J2.5 | Proposed | AD-02, AD-04 |
| J2 inquiry after technical failure | IF-02 (replacement request inquiry) | Conditional SOI-02 | AD-04/C |
| J2 lost/stolen note | Design §7.2 J2.6 | Proposed | AD-05 |

## Conditional and unresolved elements

| Element | Open item | What changes if it resolves differently |
|---|---|---|
| All IF-02 and IF-03 replacement messages | SOI-01 | If the operations do not return outcomes in-session, AD-04/B replaces the synchronous outcome with an acknowledgement, a later status and a notification path. If the servicing context needs platform change, the messages stay and CMP-04 becomes Modified |
| Eligibility response content, damaged-card disclosure | SOI-02 | If eligibility assessment cannot indicate a damaged-card disabling condition, the review presents the permissive treatment as the requirement states it (XA-02) |
| Inquiry after technical failure | SOI-02 | If inquiry is unfit, the `opt` block is removed (AD-04/A alone) |
| Additional verification | SOI-04 | Enabled per scenario by formal assessment; removed if not required |
| Address read | SOI-05, SOI-01 | Replaced by an existing path if one exists; the address also moves in the submission if it is part of the servicing context |
| Lost/stolen non-Accepted treatment | SOI-03, SOI-02 | AD-05/B adds a card inquiry after failure; AD-05/C adds a hand-off to operational follow-up |

## History

- 2026-12-03: Created (New pass).
