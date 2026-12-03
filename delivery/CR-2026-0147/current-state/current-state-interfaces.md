# Current-State Interfaces (Working): CR-2026-0147

> Working artifact of the current-state-impact workflow. Not a client artifact, not the Solution
> Design interface inventory and not an interface specification. Describes current interactions only.

**Last updated:** 2026-12-03

IF keys are workflow keys, not client interface identifiers. CMP, SRC, CON, RIM and CSG keys refer to [current-state-components.md](current-state-components.md) and [current-state-assessment.md](current-state-assessment.md); CS-nn are client gap IDs.

> The classification, impact, confidence and readiness terms below are owned by the current-state-impact workflow. They are not client-defined policy or terminology.

Only interactions the evidence establishes as existing are listed. The absent digital replacement interface is recorded as a limitation of IF-01 and IF-02 ([CON-06](current-state-assessment.md#6-established-constraints)), not as an entry.

## Summary

| Key | Source → Target | Interaction style | Impact classification | Gaps |
|---|---|---|---|---|
| IF-01 | Digital Banking Channel → Digital Banking Experience API | Synchronous request/response | Confirmed impact | None |
| IF-02 | Digital Banking Experience API → Card Servicing API | Synchronous service interaction | Confirmed impact | CS-01 |
| IF-03 | Card Servicing API → Debit Card Management Platform | Synchronous service interaction for relevant existing operations | Confirmed impact | CS-01, CS-02, CS-03, CSG-004 |
| IF-04 | Existing assisted-servicing tooling → Debit Card Management Platform | "Existing enterprise servicing integration" (sync/async not stated) | Potential impact | CS-01, CS-02, CSG-003, CSG-004 |
| IF-05 | Debit Card Management Platform → Card Fulfillment Service | Asynchronous downstream processing | Potential impact | CS-04 |
| IF-06 | Existing servicing process (calling component not established) → Customer Profile Service | Synchronous service interaction | Confirmed impact | CSG-001, CS-06 |
| IF-07 | Enterprise Identity Service → Digital Banking Channel | Not established | Potential impact | CSG-002, CS-05 |

## Interfaces

### IF-01: Digital Banking Channel → Digital Banking Experience API
- **Source:** CMP-01 Digital Banking Channel
- **Target:** CMP-02 Digital Banking Experience API
- **Purpose:** Retrieve servicing/customer-card information. [Fact: SRC-01]
- **Current interaction style:** Synchronous request/response. [Fact: SRC-01]
- **Authoritative system or responsibility boundary:** The channel does not independently determine authoritative card status; authoritative card information originates from CMP-04. [Fact: SRC-01] [Constraint: CON-01]
- **Significant data movement:** Card information for display; customer context maintained for authorized servicing calls. [Fact: SRC-01]
- **Current behaviour or limitation:** No debit-card replacement operation is currently exposed to the channel. Failures are handled through standard servicing-error behaviour without reconstructing card state from cache. [Fact: SRC-01]
- **Impact classification:** Confirmed impact — card identification (RIM-02) uses this path; the requirement for a digital replacement journey (RIM-01) meets the stated absence of a replacement operation. Establishes consideration; whether this interface changes is a `[Target-state decision required]`.
- **Evidence source:** SRC-01 §2, §3, §4, §6, §7
- **Relevant evidence gap:** None

### IF-02: Digital Banking Experience API → Card Servicing API
- **Source:** CMP-02 Digital Banking Experience API
- **Target:** CMP-03 Card Servicing API
- **Purpose:** Debit-card inquiry and supported servicing requests. [Fact: SRC-01]
- **Current interaction style:** Synchronous service interaction. [Fact: SRC-01]
- **Authoritative system or responsibility boundary:** Card information is exposed through this interface from CMP-04, the system of record. [Fact: SRC-01]
- **Significant data movement:** Card information; customer context. [Fact: SRC-01]
- **Current behaviour or limitation:** Supports card inquiry but does not currently expose the complete assisted replacement capability required by CR-2026-0147. [Fact: SRC-01]
- **Impact classification:** Confirmed impact — card identification (RIM-02) and eligibility (RIM-03) depend on information reaching the channel side through this interface. Establishes consideration; what replacement capability could be exposed depends on CS-01.
- **Evidence source:** SRC-01 §2, §3, §4
- **Relevant evidence gap:** CS-01

### IF-03: Card Servicing API → Debit Card Management Platform
- **Source:** CMP-03 Card Servicing API
- **Target:** CMP-04 Debit Card Management Platform
- **Purpose:** Retrieve authoritative card information and execute supported card servicing. [Fact: SRC-01]
- **Current interaction style:** Synchronous service interaction for relevant existing operations. [Fact: SRC-01]
- **Authoritative system or responsibility boundary:** The platform remains authoritative for card lifecycle/status and servicing restrictions. [Fact: SRC-01] [Constraint: CON-01] [Constraint: CON-02]
- **Significant data movement:** Authoritative debit-card information. [Fact: SRC-01]
- **Current behaviour or limitation:** Exact reusable replacement operations require further interface confirmation. [Fact: SRC-01] Restriction response information and failure/status semantics are not completely established. [Gap: CS-03] [Gap: CSG-004]
- **Impact classification:** Confirmed impact — eligibility (RIM-03) and lost/stolen card treatment (RIM-05) rest on status and restrictions held behind this interface. Establishes consideration; the replacement operations it could carry depend on CS-01 and CS-02.
- **Evidence source:** SRC-01 §2, §3, §6
- **Relevant evidence gap:** CS-01, CS-02, CS-03, CSG-004

### IF-04: Existing assisted-servicing tooling → Debit Card Management Platform
- **Source:** CMP-08 Existing card-servicing tooling (assisted servicing)
- **Target:** CMP-04 Debit Card Management Platform
- **Purpose:** Execute established debit-card servicing/replacement. [Fact: SRC-01]
- **Current interaction style:** "Existing enterprise servicing integration", as stated. Synchronous or asynchronous is not stated. [Fact: SRC-01]
- **Authoritative system or responsibility boundary:** The platform executes established servicing actions and is authoritative for status and restrictions. [Fact: SRC-01]
- **Significant data movement:** Replacement scenario and servicing information pass into the card-management servicing process. [Fact: SRC-01]
- **Current behaviour or limitation:** Replacement exists for assisted servicing. This does not establish that the same operation is currently suitable or available for direct digital-channel invocation. [Fact: SRC-01] [Constraint: CON-06]
- **Impact classification:** Potential impact — the only current replacement interaction; any relevance to the digital journey depends on CS-01 and on a `[Target-state decision required]`. It remains in use for assisted servicing (RIM-10).
- **Evidence source:** SRC-01 §2, §3, §4
- **Relevant evidence gap:** CS-01, CS-02, CSG-003, CSG-004

### IF-05: Debit Card Management Platform → Card Fulfillment Service
- **Source:** CMP-04 Debit Card Management Platform
- **Target:** CMP-05 Card Fulfillment Service
- **Purpose:** Initiate physical replacement-card fulfillment. [Fact: SRC-01]
- **Current interaction style:** Asynchronous downstream processing after an accepted servicing request. [Fact: SRC-01]
- **Authoritative system or responsibility boundary:** Fulfillment is an existing downstream capability, asynchronous relative to servicing initiation. [Constraint: CON-04]
- **Significant data movement:** Information required for physical-card fulfillment, produced by an accepted replacement; maintained address for fulfillment. [Fact: SRC-01]
- **Current behaviour or limitation:** Successful initiation does not mean physical card production or delivery is complete. [Fact: SRC-01] Status visibility to upstream consumers not established. [Gap: CS-04]
- **Impact classification:** Potential impact — the requirements call for no fulfillment status (RIM-08); impact depends on a `[Target-state decision required]` and on CS-04 if later work needs status.
- **Evidence source:** SRC-01 §3, §4, §6
- **Relevant evidence gap:** CS-04

### IF-06: Existing servicing process → Customer Profile Service
- **Source:** "Existing servicing process", as the evidence words it. Not an inventoried component; which component makes the call is not established. [Gap: CSG-001]
- **Target:** CMP-06 Customer Profile Service
- **Purpose:** Obtain maintained customer/address information required for servicing/fulfillment. [Fact: SRC-01]
- **Current interaction style:** Synchronous service interaction. [Fact: SRC-01]
- **Authoritative system or responsibility boundary:** Customer Profile Service is the authoritative source for maintained mailing address used by servicing. [Constraint: CON-03]
- **Significant data movement:** Maintained customer address information. [Fact: SRC-01]
- **Current behaviour or limitation:** Replacement servicing uses the maintained address; the current process does not establish an independent replacement-specific address as authoritative. [Fact: SRC-01] Rules for an address the customer says is unsuitable are incomplete. [Gap: CS-06] No current Digital Banking interaction with Customer Profile Service is established. [Gap: CSG-001]
- **Impact classification:** Confirmed impact — the delivery-destination requirement (RIM-07) relies on the maintained address supplied through this interaction today. Establishes consideration.
- **Evidence source:** SRC-01 §2, §3, §4, §7
- **Relevant evidence gap:** CSG-001, CS-06

### IF-07: Enterprise Identity Service → Digital Banking Channel
- **Source:** CMP-07 Enterprise Identity Service
- **Target:** CMP-01 Digital Banking Channel
- **Purpose:** Customer authentication and supply of established customer/session identity context. [Fact: SRC-01]
- **Current interaction style:** Not established. [Gap: CSG-002]
- **Authoritative system or responsibility boundary:** Enterprise Identity Service performs authentication. [Fact: SRC-01]
- **Significant data movement:** Customer identity/session context, which propagates to authorized downstream servicing interactions. [Fact: SRC-01]
- **Current behaviour or limitation:** Supports existing authenticated digital journeys; there is no existing digital replacement transaction. [Fact: SRC-01] Sufficiency for replacement not established. [Gap: CS-05]
- **Impact classification:** Potential impact — depends on CS-05 (RIM-09).
- **Evidence source:** SRC-01 §4, §5, §9
- **Relevant evidence gap:** CSG-002, CS-05

## History

- 2026-12-03: Created. IF-01 to IF-07 inventoried from SRC-01.
