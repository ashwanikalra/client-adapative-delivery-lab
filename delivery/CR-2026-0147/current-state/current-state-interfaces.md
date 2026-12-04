# Current-State Interfaces (Working): CR-2026-0147

> Working artifact of the current-state-impact workflow. Not a client artifact, not the Solution
> Design interface inventory and not an interface specification. Describes current interactions only.

**Last updated:** 2026-12-04

IF keys are workflow keys, not client interface identifiers. CMP, SRC, CON, RIM and CSG keys refer to [current-state-components.md](current-state-components.md) and [current-state-assessment.md](current-state-assessment.md); CS-nn are client gap IDs.

> The classification, impact, confidence and readiness terms below are owned by the current-state-impact workflow. They are not client-defined policy or terminology.

Only interactions the evidence establishes as existing are listed. The absent digital replacement interface is recorded as a limitation of IF-01 and IF-02 ([CON-06](current-state-assessment.md#6-established-constraints), [CON-09](current-state-assessment.md#6-established-constraints)), not as an entry. IF-04 is superseded by IF-08 and kept in [History](#history).

## Summary

| Key | Source → Target | Interaction style | Impact classification | Gaps |
|---|---|---|---|---|
| IF-01 | Digital Banking Channel → Digital Banking Experience API | Synchronous request/response | Confirmed impact | None |
| IF-02 | Digital Banking Experience API → Card Servicing API | Synchronous service interaction | Confirmed impact | CS-01, CS-05, CSG-004 |
| IF-03 | Card Servicing API → Debit Card Management Platform | Synchronous service interaction for relevant existing operations (replacement operations not stated) | Confirmed impact | CS-01, CS-02, CS-03, CSG-004 |
| IF-05 | Debit Card Management Platform → Card Fulfillment Service | Asynchronous downstream processing | Potential impact | CS-04 |
| IF-06 | Existing servicing process (calling component not established) → Customer Profile Service | Synchronous service interaction | Confirmed impact | CSG-001, CS-06 |
| IF-07 | Enterprise Identity Service → Digital Banking Channel | Not established | Potential impact | CSG-002, CS-05 |
| IF-08 | Existing assisted-servicing application → Card Servicing API | Not stated | Potential impact | CS-01, CS-02, CSG-003, CSG-004 |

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
- **Authoritative system or responsibility boundary:** Card information is exposed through this interface from CMP-04, the system of record. [Fact: SRC-01] Access to replacement operations is restricted to specifically approved servicing consumers. [Constraint: CON-09]
- **Significant data movement:** Card information; customer context. [Fact: SRC-01] Authenticated customer/session identity context is available to the Experience API. [Fact: SRC-25]
- **Current behaviour or limitation:** Supports card inquiry but does not currently expose the complete assisted replacement capability required by CR-2026-0147. [Fact: SRC-01] The Experience API has card-inquiry access but "does not have approved consumer access to replacement operations". The current Card Servicing API contract and consumer-access arrangements "are not sufficient to support CR-2026-0147 directly from Digital Banking without further work". The replacement operations assume servicing context that is not identical to the authenticated customer context Digital Banking supplies. [Fact: SRC-25] (Owen Clarke for the contract statement; CS-01 participants for access and context) The existing digital session "does not, by itself, establish that the consumer has been approved to perform replacement servicing" (SOI-01 authorities). The replacement outcome categories "can be made available as distinct outcomes to an appropriately authorized digital consumer through the servicing interface"; the precise consumer contract and permitted supporting information are not finalized (Owen Clarke). [Fact: SRC-26] Consumer authorization conditions require formal determination. [Gap: CS-05]
- **Impact classification:** Confirmed impact — card identification (RIM-02) and eligibility (RIM-03) depend on information reaching the channel side through this interface. Establishes consideration; what replacement capability could be exposed depends on CS-01 and a `[Target-state decision required]`.
- **Evidence source:** SRC-01 §2, §3, §4; SRC-25 §1, §3; SRC-26 SOI-01, SOI-02
- **Relevant evidence gap:** CS-01, CS-05, CSG-004

### IF-03: Card Servicing API → Debit Card Management Platform
- **Source:** CMP-03 Card Servicing API
- **Target:** CMP-04 Debit Card Management Platform
- **Purpose:** Retrieve authoritative card information and execute supported card servicing. [Fact: SRC-01] It carries the existing replacement operations on the assisted path (assisted-servicing application → Card Servicing API → Debit Card Management Platform). [Fact: SRC-25]
- **Current interaction style:** Synchronous service interaction for relevant existing operations. [Fact: SRC-01] Whether the replacement operations are among them is not stated. Victor Chen states the replacement operation returns an Accepted outcome "during the initiating servicing interaction", distinct from asynchronous fulfillment [Fact: SRC-26]; the source does not state an interaction style.
- **Authoritative system or responsibility boundary:** The platform remains authoritative for card lifecycle/status and servicing restrictions. [Fact: SRC-01] [Constraint: CON-01] [Constraint: CON-02] The replacement operations are implemented behind the Card Servicing API. [Fact: SRC-25] (Owen Clarke)
- **Significant data movement:** Authoritative debit-card information. [Fact: SRC-01] Replacement scenario and servicing information on the assisted path; replacement outcomes in four broad categories (Accepted, Eligibility restriction, Validation failure, Technical failure). [Fact: SRC-01] [Fact: SRC-25]
- **Current behaviour or limitation:** Lost/stolen replacement is a coordinated servicing operation that does not return Accepted unless the card has been made unusable; a non-Accepted outcome does not guarantee the card remains usable. [Fact: SRC-25] (Victor Chen) A technical failure does not guarantee the consumer can infer the final state of every underlying servicing action. [Fact: SRC-25] A consumer cannot reliably determine the card's final status from the replacement outcome alone; authoritative card status remains with the platform. [Fact: SRC-26] (SOI-02 authorities) Replacement-request inquiry can establish the state of a successfully recorded, identifiable request but cannot always establish the complete outcome of a lost/stolen partial failure: "a confirmed limitation of the existing capability". [Fact: SRC-26] (Owen Clarke and Victor Chen) Detailed recovery semantics [Gap: CS-02], restriction response information [Gap: CS-03] and the detailed digital-consumer outcome contract [Gap: CSG-004] are not established.
- **Impact classification:** Confirmed impact — eligibility (RIM-03), lost/stolen card treatment (RIM-05) and the card status after a lost/stolen partial failure (RIM-11) rest on status, restrictions and replacement operations held behind this interface. Establishes consideration; whether and how a digital request uses it depends on CS-01 and a `[Target-state decision required]`.
- **Evidence source:** SRC-01 §2, §3, §6; SRC-25 §1, §2, §4; SRC-26 SOI-01, SOI-02
- **Relevant evidence gap:** CS-01, CS-02, CS-03, CSG-004

### IF-05: Debit Card Management Platform → Card Fulfillment Service
- **Source:** CMP-04 Debit Card Management Platform
- **Target:** CMP-05 Card Fulfillment Service
- **Purpose:** Initiate physical replacement-card fulfillment. [Fact: SRC-01]
- **Current interaction style:** Asynchronous downstream processing after an accepted servicing request. [Fact: SRC-01] Physical-card fulfillment is asynchronous. [Fact: SRC-25]
- **Authoritative system or responsibility boundary:** Fulfillment is an existing downstream capability, asynchronous relative to servicing initiation. [Constraint: CON-04]
- **Significant data movement:** Information required for physical-card fulfillment, produced by an accepted replacement; maintained address for fulfillment. [Fact: SRC-01]
- **Current behaviour or limitation:** Successful initiation does not mean physical card production or delivery is complete. [Fact: SRC-01] Failure or delay after replacement acceptance does not reverse a lost/stolen card being made unusable. [Fact: SRC-25] Status visibility to upstream consumers not established. [Gap: CS-04]
- **Impact classification:** Potential impact — the requirements call for no fulfillment status (RIM-08); impact depends on a `[Target-state decision required]` and on CS-04 if later work needs status.
- **Evidence source:** SRC-01 §3, §4, §6; SRC-25 §2
- **Relevant evidence gap:** CS-04

### IF-06: Existing servicing process → Customer Profile Service
- **Source:** "Existing servicing process", as the evidence words it. Not an inventoried component; which component makes the call is not established. [Gap: CSG-001]
- **Target:** CMP-06 Customer Profile Service
- **Purpose:** Obtain maintained customer/address information required for servicing/fulfillment. [Fact: SRC-01]
- **Current interaction style:** Synchronous service interaction. [Fact: SRC-01]
- **Authoritative system or responsibility boundary:** Customer Profile Service is the authoritative source for maintained mailing address used by servicing. [Constraint: CON-03]
- **Significant data movement:** Maintained customer address information. [Fact: SRC-01] Delivery information is part of the servicing context the replacement operations require: "Maintained customer delivery-address information obtained through the established servicing process". [Fact: SRC-26] (SOI-01 authorities)
- **Current behaviour or limitation:** Replacement servicing uses the maintained address; the current process does not establish an independent replacement-specific address as authoritative. [Fact: SRC-01] The current assisted-servicing process obtains the address from the maintained customer profile, and the replacement operation does not require the customer to enter a new address. [Fact: SRC-26] Rules for an unsuitable or unavailable maintained address "remain a servicing consideration". [Gap: CS-06] No current Digital Banking interaction with Customer Profile Service is established, and SRC-26 does not identify the calling component. [Gap: CSG-001]
- **Impact classification:** Confirmed impact — the delivery-destination requirement (RIM-07) relies on the maintained address supplied through this interaction today. Establishes consideration.
- **Evidence source:** SRC-01 §2, §3, §4, §7; SRC-26 SOI-01
- **Relevant evidence gap:** CSG-001, CS-06

### IF-07: Enterprise Identity Service → Digital Banking Channel
- **Source:** CMP-07 Enterprise Identity Service
- **Target:** CMP-01 Digital Banking Channel
- **Purpose:** Customer authentication and supply of established customer/session identity context. [Fact: SRC-01]
- **Current interaction style:** Not established. [Gap: CSG-002]
- **Authoritative system or responsibility boundary:** Enterprise Identity Service performs authentication. [Fact: SRC-01]
- **Significant data movement:** Customer identity/session context, which propagates to authorized downstream servicing interactions. [Fact: SRC-01] Authenticated customer/session identity context is available to the Experience API. [Fact: SRC-25] (Identity & Access Engineering)
- **Current behaviour or limitation:** Supports existing authenticated digital journeys; there is no existing digital replacement transaction. [Fact: SRC-01] The existing identity framework supports additional customer verification for selected sensitive servicing activities, not automatically applied to every authenticated transaction; its existence does not establish that it is required for this change. [Fact: SRC-25] SRC-25 does not name the authentication service or identity framework. Sufficiency for replacement not established. [Gap: CS-05]
- **Impact classification:** Potential impact — depends on CS-05 (RIM-09).
- **Evidence source:** SRC-01 §4, §5, §9; SRC-25 §3
- **Relevant evidence gap:** CSG-002, CS-05

### IF-08: Existing assisted-servicing application → Card Servicing API
- **Source:** CMP-08 Existing card-servicing tooling (assisted servicing), which SRC-25 calls "the assisted-servicing application"
- **Target:** CMP-03 Card Servicing API
- **Purpose:** Invoke the existing replacement operations (replacement eligibility assessment, damaged-card replacement, lost/stolen-card replacement, replacement request inquiry) for assisted servicing. [Fact: SRC-25] Execution continues to Debit Card Management Platform through IF-03. [Fact: SRC-25] (Client Delivery Lead path confirmation; SRC-01 §3 describes the same integration generally as an "existing enterprise servicing integration")
- **Current interaction style:** Not stated. [Fact: SRC-01] [Fact: SRC-25] Accepted is returned "during the initiating servicing interaction" (Victor Chen); no interaction style is stated. [Fact: SRC-26]
- **Authoritative system or responsibility boundary:** Access to replacement operations is restricted to specifically approved servicing consumers; the assisted-servicing application has that access. [Constraint: CON-09] [Fact: SRC-25] The current consumer contract and authorization arrangements were established for assisted-servicing applications. [Fact: SRC-26] (Owen Clarke) The platform executes established servicing actions and is authoritative for status and restrictions. [Fact: SRC-01]
- **Significant data movement:** Replacement scenario and servicing information, including the servicing context the operations assume. [Fact: SRC-01] [Fact: SRC-25] That context comprises customer identity, card identity, replacement reason, servicing authorization context, servicing origin and delivery information (maintained address obtained through the established servicing process). [Fact: SRC-26] (SOI-01 authorities) Outcomes in four broad categories, with categorized restriction outcomes (some with operational information intended for servicing staff) and general validation-problem information. [Fact: SRC-25]
- **Current behaviour or limitation:** Replacement exists for assisted servicing. This does not establish that the same operation is suitable or available for direct digital-channel invocation. [Fact: SRC-01] [Constraint: CON-06] The outcome model is designed around assisted servicing. [Fact: SRC-25] (Owen Clarke) The operations "do not inherently require a human employee to initiate replacement". [Fact: SRC-26] (Owen Clarke) Detailed contract and authorization changes for other consumers remain open. [Gap: CS-01] Application identity and owner not established. [Gap: CSG-003]
- **Impact classification:** Potential impact — the only current replacement interaction; any relevance to the digital journey depends on CS-01 and on a `[Target-state decision required]`. It remains in use for assisted servicing (RIM-10).
- **Evidence source:** SRC-01 §2, §3, §4; SRC-25 §1, §4, Follow-up confirmations; SRC-26 SOI-01
- **Relevant evidence gap:** CS-01, CS-02, CSG-003, CSG-004

## History

- 2026-12-03: Created. IF-01 to IF-07 inventoried from SRC-01.
- 2026-12-03 (Resume pass): IF-08 added and IF-04 superseded (cause: the Client Delivery Lead confirms that the SRC-01 §3 integration is the path "existing assisted-servicing application → Card Servicing API → Debit Card Management Platform", SRC-25 Follow-up confirmations). IF-02, IF-03, IF-05 and IF-07 extended with SRC-25 facts; IF-02 boundary and IF-03 purpose updated. IF-03 style unchanged. CSG-005 linked to IF-03.
  - *Superseded (IF-04, key retained, not reused):*
    > ### IF-04: Existing assisted-servicing tooling → Debit Card Management Platform
    > - **Source:** CMP-08 Existing card-servicing tooling (assisted servicing)
    > - **Target:** CMP-04 Debit Card Management Platform
    > - **Purpose:** Execute established debit-card servicing/replacement. [Fact: SRC-01]
    > - **Current interaction style:** "Existing enterprise servicing integration", as stated. Synchronous or asynchronous is not stated. [Fact: SRC-01]
    > - **Authoritative system or responsibility boundary:** The platform executes established servicing actions and is authoritative for status and restrictions. [Fact: SRC-01]
    > - **Significant data movement:** Replacement scenario and servicing information pass into the card-management servicing process. [Fact: SRC-01]
    > - **Current behaviour or limitation:** Replacement exists for assisted servicing. This does not establish that the same operation is currently suitable or available for direct digital-channel invocation. [Fact: SRC-01] [Constraint: CON-06]
    > - **Impact classification:** Potential impact — the only current replacement interaction; any relevance to the digital journey depends on CS-01 and on a `[Target-state decision required]`. It remains in use for assisted servicing (RIM-10).
    > - **Evidence source:** SRC-01 §2, §3, §4
    > - **Relevant evidence gap:** CS-01, CS-02, CSG-003, CSG-004
  - *Superseded:* IF-03 Purpose "Retrieve authoritative card information and execute supported card servicing." (now extended with the assisted replacement path); IF-03 limitation "Exact reusable replacement operations require further interface confirmation. [Fact: SRC-01] Restriction response information and failure/status semantics are not completely established. [Gap: CS-03] [Gap: CSG-004]" (cause: SRC-25 §1, §2, §4).
- 2026-12-04 (third Resume pass): IF-02, IF-03, IF-06 and IF-08 extended with SRC-26 facts (servicing context, consumer authorization, digital availability of outcome categories, final-status and inquiry limitations, Accepted returned during the initiating interaction, delivery-address source). No interaction style changed: SRC-26 states when Accepted is returned, not a style. Impact classifications unchanged. CSG-005 removed from IF-03 (resolved by F01-S01-AC16, AC17). CS-05 and CSG-004 added to IF-02.
  - *Superseded (IF-02 gaps):* "CS-01".
  - *Superseded (IF-03):* "Detailed recovery semantics [Gap: CS-02], restriction response information [Gap: CS-03] and digital-consumer outcome exposure [Gap: CSG-004] are not established."; impact basis "eligibility (RIM-03) and lost/stolen card treatment (RIM-05) rest on …"; gaps "CS-01, CS-02, CS-03, CSG-004, CSG-005" (cause: SRC-26 SOI-02; CSG-005 resolved).
  - *Superseded (IF-06):* "Rules for an address the customer says is unsuitable are incomplete. [Gap: CS-06] No current Digital Banking interaction with Customer Profile Service is established. [Gap: CSG-001]".
  - *Superseded (IF-08):* "The servicing context assumed is not described. [Gap: CS-01]" (cause: SRC-26 SOI-01 describes it).
