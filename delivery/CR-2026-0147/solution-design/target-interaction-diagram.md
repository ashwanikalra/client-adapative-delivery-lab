# Target Interaction Diagram (Provisional): CR-2026-0147

> Provisional target-state diagram from the target-state-solution-design workflow. Shows a proposed
> solution that is not reviewed or approved. Agrees with [solution-design.md](solution-design.md).

**Client diagram requirement met:** Solution interaction/data-flow diagram, which "shows significant runtime interactions and relevant information movement for the replacement journey" ([solution-assessment-start.md — Required architecture diagrams](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-start.md#required-architecture-diagrams), Client Delivery Lead, stated for CR-2026-0147)
**Last updated:** 2026-12-04

> The labels, statuses, dispositions and readiness terms below are owned by the target-state-solution-design workflow. They are not client-defined policy or terminology.

## Legend

- Keys are workflow keys, not client identifiers. Participant labels carry each component's impact.
- Message prefixes: `Existing:` is an established interaction that is reused; `Proposed:` is new or enhanced; `Conditional SOI-nn:` depends on an open item.
- `->>` is a request, `-->>` a response and `-)` an asynchronous hand-off. Replacement operations are shown as request/response because AD-04/A proposes synchronous use. REF-32 records that Accepted is returned "during the initiating servicing interaction". The style of TIF-03 is not proposed; it is drawn as a plain request.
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
    CMP02->>CMP03: Proposed: IF-02 eligibility assessment with servicing context - customer, card, reason, digital origin, servicing authorization context - AD-01
    Note over CMP02,CMP03: Open SOI-04 - authorization conditions for the digital consumer
    CMP03->>CMP04: Existing: IF-03 replacement eligibility assessment
    CMP04-->>CMP03: Existing: eligibility outcome category
    CMP03-->>CMP02: Proposed: digital-consumer outcome category
    Note over CMP02,CMP04: Open SOI-08 - whether a damaged-card disabling condition can be indicated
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
    participant CSO as Card Servicing Operations - existing team

    opt Conditional SOI-04 - lost or stolen, or as formal assessment requires
        CMP01->>CMP07: Conditional SOI-04: TIF-02 additional customer verification - AD-06
        CMP07-->>CMP01: Conditional SOI-04: verification result
    end
    CUST->>CMP01: Proposed: confirm request
    CMP01->>CMP02: Proposed: IF-01 submit replacement for card and reason
    CMP02->>CMP03: Proposed: IF-02 damaged or lost-stolen replacement with servicing context - AD-01, AD-04
    CMP03->>CMP04: Existing: IF-03 replacement operation
    Note over CMP04: Existing: re-evaluates servicing conditions - SASM-01. Lost-stolen - card made unusable before Accepted. Outcome returned within the initiating interaction
    alt Accepted
        CMP04-->>CMP03: Existing: Accepted
        CMP04-)CMP05: Existing: IF-05 fulfillment initiation, asynchronous
        CMP03-->>CMP02: Proposed: Accepted
        CMP02-->>CMP01: Proposed: successfully submitted - AD-04
        CMP01-->>CUST: Proposed: confirmation - card, reason, existing-card status, delivery destination
    else Damaged - eligibility restriction, validation failure or technical failure
        CMP04-->>CMP03: Existing: outcome category
        CMP03-->>CMP02: Proposed: digital-consumer outcome category
        CMP02-->>CMP01: Proposed: cannot be completed digitally, not submitted, staff information withheld - AD-02, AD-04
        CMP01-->>CUST: Proposed: not completed digitally, guidance to assisted servicing
    else Lost or stolen - any outcome other than Accepted, or no response
        CMP04-->>CMP03: Existing: outcome category
        CMP03-->>CMP02: Proposed: digital-consumer outcome category
        CMP02->>CMP03: Proposed: IF-02 card inquiry for existing card status - AD-05
        CMP03->>CMP04: Existing: IF-03 card inquiry
        CMP04-->>CMP03: Existing: authoritative card information
        CMP03-->>CMP02: Existing: card information
        Note over CMP02,CMP04: Open SOI-11 - whether this status can be presented as confirmed unusable
        CMP02->>CSO: Proposed: TIF-03 exception referral - customer, card, outcome - sensitive - AD-05
        Note over CMP02,CSO: Open SOI-10 - referral mechanism and which outcomes are referred
        alt Unusable status confirmed
            CMP02-->>CMP01: Proposed: not completed digitally, card confirmed unusable - AD-05
            CMP01-->>CUST: Proposed: not completed digitally, card can no longer be used, guidance to prompt assisted service
        else Final status uncertain, or status read fails
            CMP02-->>CMP01: Proposed: not completed digitally, card status not confirmed - AD-05
            CMP01-->>CUST: Proposed: not completed digitally, no usable or unusable status presented as confirmed, guidance to prompt assisted service
        end
    end
```

## Element mapping

| Diagram element | Design key | Impact or interaction status | Governing AD / source |
|---|---|---|---|
| Customer | Role named in the requirements | Person | — |
| CMP01 to CMP07 participants | CMP-01 to CMP-07 | As labelled (design §9) | Design §9 |
| Card Servicing Operations participant | Operational team named in [REF-32](solution-design.md#22-supporting-references) (design §7.3) | Existing team, handling unchanged | AD-05 |
| J1 identity context | IF-07 | Existing | Current state |
| J1 card list (IF-01 → IF-03 and back) | IF-01, IF-02, IF-03 | Existing | Current state |
| J1 eligibility request | IF-01 (enhanced) | Proposed | AD-03 |
| J1 eligibility assessment | IF-02 (enhanced) Proposed; IF-03 Existing | Proposed / Existing | AD-01, AD-03 |
| J1 address read | TIF-01 | Conditional SOI-05 | AD-07 |
| J1 review and guidance responses | Design §7.2 J1.5–J1.7 | Proposed | AD-02, AD-03 |
| J2 verification | TIF-02 | Conditional SOI-04 | AD-06 |
| J2 submission | IF-01 (enhanced), IF-02 (enhanced) Proposed; IF-03 Existing | Proposed / Existing | AD-01, AD-04 |
| J2 platform note | Design §7.2 J2.2 | Existing platform behaviour; reliance on re-evaluation is an assumption | SASM-01; [REF-13](solution-design.md#22-supporting-references) §2; REF-32 |
| J2 fulfillment | IF-05 | Existing | Current state |
| J2 Accepted and damaged branches | Design §7.2 J2.3–J2.5 | Proposed | AD-02, AD-04 |
| J2 lost/stolen card inquiry | IF-02 (existing card inquiry, used by AD-05), IF-03 | Proposed / Existing | AD-05 |
| J2 exception referral | TIF-03 | Proposed; mechanism open SOI-10 | AD-05 |
| J2 lost/stolen outcome branches | Design §7.2 J2.6 | Proposed | AD-05 |

## Conditional and unresolved elements

| Element | Open item | What changes if it resolves differently |
|---|---|---|
| Eligibility response content, damaged-card disclosure | SOI-08 | If eligibility assessment cannot indicate a damaged-card disabling condition, the review presents the permissive treatment as the requirement states it (XA-02) |
| Lost/stolen card inquiry and the "confirmed" branch | SOI-11 | If the inquiry cannot yield a confirmable status, only the "uncertain" branch remains (the AD-05/A presentation). The referral is unaffected |
| Exception referral | SOI-10 | The mechanism may route via the assisted-servicing tooling or another path. Detailed design may narrow which outcome categories are referred |
| Additional verification | SOI-04, SOI-09 | Enabled per scenario by formal assessment; removed if not required |
| Address read | SOI-05 | Replaced by an existing path if one exists |
| Inquiry after a technical failure (AD-04/C, not drawn) | Detailed interface design (CSG-004) | If adopted, CMP-02 checks replacement-request inquiry for an identifiable request before answering, and shows confirmation if it was Accepted |

## History

- 2026-12-03: Created (New pass).
- 2026-12-04: Revision pass, regenerated from the revised design.
  - The "Conditional SOI-01" prefixes on replacement messages are replaced by "Proposed:" (digital-consumer contract) and "Existing:" (platform operation). Cause: REF-32 SOI-01.
  - The J2 outcome branches are restructured. There is a damaged non-Accepted branch, and a lost/stolen non-Accepted branch with the card inquiry, the TIF-03 referral and the AC17 confirmed/uncertain alternatives (AD-05 revised).
  - The AD-04/C inquiry is removed from the diagram; it is now for detailed interface design. Card Servicing Operations is added as a participant.
  - *Superseded*, quoted:
    - "opt Conditional SOI-02 - AD-04/C, only if inquiry can establish the final state";
    - "Note over CMP01,CMP02: Lost-stolen and not Accepted - never shown as still usable, guidance enables prompt assisted service - AD-05";
    - "Note over CMP01,CMP04: Open SOI-03 - what the customer is told about the existing card. Open SOI-02 - whether a partial failure reaches operational follow-up without the assisted application";
    - "Note over CMP02,CMP03: Open SOI-02 - outcome information available to a digital consumer, and whether a damaged-card servicing condition can be indicated";
    - conditional-elements rows for SOI-01 ("If the operations do not return outcomes in-session, AD-04/B replaces the synchronous outcome …"), SOI-02 ("If inquiry is unfit, the `opt` block is removed") and SOI-03/SOI-02 ("AD-05/B adds a card inquiry after failure; AD-05/C adds a hand-off to operational follow-up").

    Cause: REF-32; AC16, AC17.
