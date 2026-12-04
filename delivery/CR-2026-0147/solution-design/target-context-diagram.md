# Target Context Diagram (Provisional): CR-2026-0147

> Provisional target-state diagram from the target-state-solution-design workflow. Shows a proposed
> solution that is not reviewed or approved. Agrees with [solution-design.md](solution-design.md).

**Client diagram requirement met:** Solution context diagram, which "shows the digital-banking capability, relevant existing systems/services and external boundaries involved in the change" ([solution-assessment-start.md — Required architecture diagrams](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-start.md#required-architecture-diagrams), Client Delivery Lead, stated for CR-2026-0147)
**Last updated:** 2026-12-03

> The labels, statuses, dispositions and readiness terms below are owned by the target-state-solution-design workflow. They are not client-defined policy or terminology.

## Legend

- Keys are workflow keys, not client identifiers. CMP and IF keys are from the [current-state assessment](../current-state/current-state-assessment.md). TIF, AD and SOI keys are from [solution-design.md](solution-design.md) and [solution-open-items.md](solution-open-items.md).
- **Nodes** carry their impact in text: *Reused unchanged*, *Modified*, *Unresolved*. A dashed outline marks unresolved or conditional elements. Fill colour repeats the text and is not the only signal.
- **Lines:** `-->` *Existing*, an established interaction that is reused; `==>` *Proposed*, a new or enhanced interaction; `-.->` *Conditional SOI-nn*, an interaction that depends on an open item.
- **Boundaries** group systems by the owning team the evidence records ([current-state-evidence-pack.md §1](../../../enterprise-inputs/changes/CR-2026-0147/current-state-evidence-pack.md)), except the card-servicing environment, a term the evidence uses for where restrictions are enforced.
- Interaction styles appear only where current-state evidence records them or an AD proposes them.

## Diagram

```mermaid
flowchart LR
    CUST["Customer<br/>existing personal-banking customer, authenticated"]
    REP["Servicing representative"]

    subgraph DIGITAL["Digital-banking capability"]
        CMP01["CMP-01 · Digital Banking Channel<br/>Modified"]
        CMP02["CMP-02 · Digital Banking Experience API<br/>Modified"]
    end

    subgraph IDENT["Identity and Access Engineering"]
        CMP07["CMP-07 · Enterprise Identity Service<br/>Unresolved - SOI-04"]
    end

    subgraph CARDENV["Card-servicing environment"]
        CMP03["CMP-03 · Card Servicing API<br/>Modified"]
        CMP04["CMP-04 · Debit Card Management Platform<br/>Reused unchanged - Conditional SOI-01"]
    end

    subgraph ASSIST["Assisted servicing - owner not established"]
        CMP08["CMP-08 · Existing card-servicing tooling<br/>Reused unchanged"]
    end

    subgraph CUSTPLAT["Customer Platforms"]
        CMP06["CMP-06 · Customer Profile Service<br/>Reused unchanged"]
    end

    subgraph FULFIL["Card Operations Technology"]
        CMP05["CMP-05 · Card Fulfillment Service<br/>Reused unchanged"]
    end

    SVCPROC["Existing servicing process<br/>calling component not established - CSG-001"]

    CUST ==>|"Proposed · replacement journey - AD-02"| CMP01
    CMP07 -->|"IF-07 · Existing · authentication and identity context"| CMP01
    CMP01 -.->|"TIF-02 · Conditional SOI-04 · additional verification - AD-06"| CMP07

    CMP01 -->|"IF-01 · Existing · card information, synchronous"| CMP02
    CMP01 ==>|"IF-01 · Proposed enhancement · replacement requests and customer-safe outcomes - AD-02"| CMP02

    CMP02 -->|"IF-02 · Existing · card inquiry, synchronous"| CMP03
    CMP02 ==>|"IF-02 · Proposed enhancement · digital-consumer eligibility and replacement - AD-01, scope Conditional SOI-01"| CMP03

    CMP02 -.->|"TIF-01 · Conditional SOI-05 · read maintained address - AD-07"| CMP06

    CMP03 -->|"IF-03 · Existing · card information and replacement operations - Conditional SOI-01"| CMP04
    CMP04 -->|"IF-05 · Existing · fulfillment initiation, asynchronous"| CMP05
    SVCPROC -->|"IF-06 · Existing · maintained address, synchronous"| CMP06

    CMP01 ==>|"Proposed · guidance to assisted servicing, channel open RD-15 - AD-04, AD-05"| CUST
    CUST -->|"Existing · contacts assisted servicing"| REP
    REP -->|"Existing · uses"| CMP08
    CMP08 -->|"IF-08 · Existing · assisted replacement"| CMP03

    classDef reused fill:#e8f0e8,stroke:#4a7a4a,color:#1a1a1a
    classDef modified fill:#fff2cc,stroke:#b38f00,color:#1a1a1a
    classDef unresolved fill:#f2f2f2,stroke:#666666,stroke-dasharray:5 5,color:#1a1a1a
    classDef person fill:#ffffff,stroke:#333333,color:#1a1a1a

    class CMP05,CMP06,CMP08 reused
    class CMP01,CMP02,CMP03 modified
    class CMP07,CMP04,SVCPROC unresolved
    class CUST,REP person
```

CMP-04 is drawn with the dashed outline because its *Reused unchanged* impact is conditional on SOI-01. Its label states the impact.

## Element mapping

| Diagram element | Design key | Impact or interaction status | Governing AD / source |
|---|---|---|---|
| Customer | Role named in the requirements ([F01 — Customer/user groups](../requirements/feature.md#customeruser-groups)) | Person | — |
| Servicing representative | Role named in the evidence ([current-state-evidence-pack.md §2](../../../enterprise-inputs/changes/CR-2026-0147/current-state-evidence-pack.md)) | Person | — |
| CMP01 | CMP-01 | Modified | AD-02, AD-04, AD-05, AD-06 |
| CMP02 | CMP-02 | Modified | AD-01, AD-02, AD-03, AD-04, AD-07 |
| CMP03 | CMP-03 | Modified | AD-01 |
| CMP04 | CMP-04 | Reused unchanged, Conditional SOI-01 | AD-01 |
| CMP05 | CMP-05 | Reused unchanged | — |
| CMP06 | CMP-06 | Reused unchanged | AD-07 |
| CMP07 | CMP-07 | Unresolved | AD-06 |
| CMP08 | CMP-08 | Reused unchanged | AD-01, AD-05 |
| SVCPROC | Source of IF-06 as the evidence words it; not a component | Unresolved (CSG-001) | [current-state-interfaces.md — IF-06](../current-state/current-state-interfaces.md#if-06-existing-servicing-process--customer-profile-service) |
| Customer → CMP01 | Journey step J1/J2 (design §7.2) | Proposed | AD-02 |
| CMP07 → CMP01 | IF-07 | Existing | Current state |
| CMP01 → CMP07 | TIF-02 | Conditional SOI-04 | AD-06 |
| CMP01 → CMP02 (two lines) | IF-01 | Existing (card information); Proposed enhancement (replacement) | AD-02 |
| CMP02 → CMP03 (two lines) | IF-02 | Existing (card inquiry); Proposed enhancement (replacement), scope Conditional SOI-01 | AD-01 |
| CMP02 → CMP06 | TIF-01 | Conditional SOI-05 | AD-07 |
| CMP03 → CMP04 | IF-03 | Existing, Conditional SOI-01 | AD-01 |
| CMP04 → CMP05 | IF-05 | Existing | Current state |
| SVCPROC → CMP06 | IF-06 | Existing | Current state |
| CMP01 → Customer | Journey step J1.5 / J2.4–J2.6 (guidance) | Proposed | AD-04, AD-05 |
| Customer → Servicing representative → CMP08 | Existing assisted process ([current-state-evidence-pack.md §2](../../../enterprise-inputs/changes/CR-2026-0147/current-state-evidence-pack.md)) | Existing | Current state |
| CMP08 → CMP03 | IF-08 | Existing | Current state |

## Conditional and unresolved elements

| Element | Open item | What changes if it resolves differently |
|---|---|---|
| IF-02 replacement enhancement; CMP-04 impact; IF-03 | SOI-01 | If the servicing context cannot be supplied at the API level, CMP-04 becomes Modified on the same path. If outcomes are not returned in-session, the asynchronous fallback AD-04/B adds a status and notification path that is not drawn here |
| TIF-01 | SOI-05 | If an existing Digital Banking path to the maintained address exists, it replaces TIF-01 (AD-07/B). If the address is part of the servicing context (SOI-01), it also moves in the IF-02 request |
| TIF-02; CMP-07 impact | SOI-04 | Formal control assessment sets whether verification applies per scenario. If none is required, TIF-02 is removed and CMP-07 is reused unchanged |
| Lost/stolen non-Accepted handling (not drawn) | SOI-02, SOI-03 | AD-05/B adds a card-status read over the existing IF-02 inquiry. AD-05/C adds a hand-off into operational follow-up whose target and owner are not established (CSG-003). Neither is drawn because neither is recommended unless its condition resolves |
| SVCPROC | CSG-001 | Identifies the calling component of IF-06 |

## History

- 2026-12-03: Created (New pass).
