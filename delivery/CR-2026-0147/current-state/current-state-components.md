# Current-State Components (Working): CR-2026-0147

> Working artifact of the current-state-impact workflow. Not a client artifact and not the
> Solution Design impacted-component inventory. Describes current components only.

**Last updated:** 2026-12-03

CMP keys are workflow keys, not client system identifiers. Component names are as the evidence gives them. SRC, CON, RIM and CSG keys refer to [current-state-assessment.md](current-state-assessment.md); CS-nn are client gap IDs.

> The classification, impact, confidence and readiness terms below are owned by the current-state-impact workflow. They are not client-defined policy or terminology.

Named leads below are recorded as the evidence pack names them: people who confirmed current-state evidence for their systems. The client has not stated that they are the designated application/engineering representatives for this solution assessment ([SRC-08](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-participants.md)).

## Summary

| Key | Name | Impact classification | Confidence | Gaps |
|---|---|---|---|---|
| CMP-01 | Digital Banking Channel | Confirmed impact | High | CS-05 |
| CMP-02 | Digital Banking Experience API | Confirmed impact | High | CS-01, CSG-001 |
| CMP-03 | Card Servicing API | Confirmed impact | Medium | CS-01, CS-03, CSG-004 |
| CMP-04 | Debit Card Management Platform | Confirmed impact | High | CS-01, CS-02, CS-03, CSG-004 |
| CMP-05 | Card Fulfillment Service | Potential impact | Medium | CS-04 |
| CMP-06 | Customer Profile Service | Confirmed impact | Medium | CS-06, CSG-001 |
| CMP-07 | Enterprise Identity Service | Potential impact | Low | CS-05, CSG-002 |
| CMP-08 | Existing card-servicing tooling (assisted servicing) | Potential impact | Low | CSG-003, CS-01 |

## Components

### CMP-01: Digital Banking Channel
- **Current responsibility:** Authenticated web/mobile banking experience and customer-facing servicing journeys. [Fact: SRC-01]
- **Technical owner / authoritative role:** Owner / technical authority: Digital Banking Engineering; Application Lead: Marcus Lee, named in the evidence pack as responsible lead for Digital Banking current behaviour and ownership. [Fact: SRC-01]
- **Relevance to the change:** The evidence records that it "would host the customer-facing replacement journey". [Fact: SRC-01] The accepted scope places the capability in the existing authenticated digital-banking experience. [Requirement: [FB-01](../requirements/feature.md#high-level-functional-requirements)]
- **Current behaviour:** Displays the customer's debit cards; does not provide debit-card replacement. Does not independently determine authoritative card status and holds no authoritative copy of card status, eligibility or fulfillment status. Handles card-retrieval failures through standard servicing-error behaviour without reconstructing state from cache. Operates within the established authenticated session. [Fact: SRC-01] No Digital Banking operational dashboard or support procedure exists for digital replacement. [Fact: SRC-01]
- **Impact classification:** Confirmed impact
- **Reason / evidence for classification:** The accepted requirement needs a replacement journey in authenticated digital banking; this component is that experience and has no replacement journey today (RIM-01). Establishes change.
- **Evidence source:** SRC-01 §1, §2, §4, §5, §6; SRC-13
- **Assumption / gap reference:** CS-05 (authentication/control sufficiency)
- **Confidence:** High

### CMP-02: Digital Banking Experience API
- **Current responsibility:** Backend-for-channel services used by Digital Banking to retrieve customer/account/card information and invoke supported servicing capabilities. [Fact: SRC-01]
- **Technical owner / authoritative role:** Owner: Digital Banking Services; Engineering Lead: Nina Patel, named in the evidence pack as responsible lead for Experience API current responsibilities. [Fact: SRC-01]
- **Relevance to the change:** Current card information used by Digital Banking flows through this layer; Digital Banking operates through it for card information [Constraint: CON-05]. [Fact: SRC-01]
- **Current behaviour:** Retrieves card information through Card Servicing API (IF-02) and maintains the customer context necessary for authorized servicing calls. No replacement operation currently exists here. [Fact: SRC-01] No current interaction with Customer Profile Service is established. [Gap: CSG-001]
- **Impact classification:** Confirmed impact
- **Reason / evidence for classification:** The requirement for the customer to identify their card (RIM-02) relies on card information that currently reaches the channel only through this layer. Establishes consideration. Whether it changes is a `[Target-state decision required]`.
- **Evidence source:** SRC-01 §1, §2, §3, §5, §7
- **Assumption / gap reference:** CS-01, CSG-001
- **Confidence:** High

### CMP-03: Card Servicing API
- **Current responsibility:** Enterprise servicing interface for debit-card inquiry and selected card-servicing operations. [Fact: SRC-01]
- **Technical owner / authoritative role:** Owner: Card Technology; Application Lead: Owen Clarke, named in the evidence pack as responsible lead for Card Servicing behaviour and interface constraints. [Fact: SRC-01]
- **Relevance to the change:** Provides current card information and some servicing capabilities; "expected to be materially relevant because existing card status and servicing information originates behind this interface". [Fact: SRC-01]
- **Current behaviour:** Obtains authoritative card information from Debit Card Management Platform (IF-03). Supports card inquiry but does not currently expose the complete assisted replacement capability (IF-02 limitation). Exact reusable replacement operations require further interface confirmation. [Fact: SRC-01]
- **Impact classification:** Confirmed impact
- **Reason / evidence for classification:** Card identification (RIM-02) and authoritative eligibility (RIM-03) currently depend on information obtained through this interface. Establishes consideration. The source qualifies material relevance as "expected"; what replacement capability it can expose is not established.
- **Evidence source:** SRC-01 §1, §2, §3
- **Assumption / gap reference:** CS-01, CS-03, CSG-004
- **Confidence:** Medium

### CMP-04: Debit Card Management Platform
- **Current responsibility:** System of record for debit-card lifecycle/status and execution of established debit-card servicing actions. [Fact: SRC-01]
- **Technical owner / authoritative role:** Owner: Card Platforms; Platform Lead: Victor Chen, named in the evidence pack as responsible lead for platform responsibilities and card-status authority. [Fact: SRC-01]
- **Relevance to the change:** Existing replacement servicing ultimately uses this platform; it maintains authoritative card status. [Fact: SRC-01]
- **Current behaviour:** Authoritative, with established card-servicing processes, for card status and servicing restrictions [Constraint: CON-01] [Constraint: CON-02]. Executes assisted replacement via IF-04. Damaged: existing card can remain active during the normal replacement period unless an applicable servicing condition requires otherwise. Lost/stolen: existing card made unusable as part of accepting replacement. Initiates fulfillment asynchronously (IF-05). [Fact: SRC-01] Transaction boundary for lost/stolen not established. [Gap: CS-02] Card Platform operations have production monitoring and support ownership. [Fact: SRC-01]
- **Impact classification:** Confirmed impact
- **Reason / evidence for classification:** Eligibility (RIM-03), lost/stolen card treatment (RIM-05) and damaged-card treatment (RIM-06) rest on status and restrictions held authoritatively here. Establishes consideration. Whether and how it changes is a `[Target-state decision required]` dependent on CS-01 and CS-02.
- **Evidence source:** SRC-01 §1, §2, §3, §6, §7; SRC-02 RD-11
- **Assumption / gap reference:** CS-01, CS-02, CS-03, CSG-004
- **Confidence:** High

### CMP-05: Card Fulfillment Service
- **Current responsibility:** Processes requests for physical card production and delivery. [Fact: SRC-01]
- **Technical owner / authoritative role:** Owner: Card Operations Technology; Application Lead: Rachel Morgan, named in the evidence pack as responsible lead for existing fulfillment processing. [Fact: SRC-01]
- **Relevance to the change:** Existing replacement processing results in a fulfillment request. [Fact: SRC-01]
- **Current behaviour:** Receives fulfillment initiation asynchronously after an accepted servicing request; successful initiation does not mean production or delivery is complete. Card Fulfillment operations have production monitoring and support ownership. [Fact: SRC-01] Fulfillment status available to upstream consumers is not established. [Gap: CS-04]
- **Impact classification:** Potential impact
- **Reason / evidence for classification:** Replacement leads to fulfillment today, but the accepted requirements call for no fulfillment status or delivery timeframe (RIM-08). Any impact depends on how a digital request reaches replacement servicing (`[Target-state decision required]`) and on CS-04 if later work (RD-20) needs status.
- **Evidence source:** SRC-01 §1, §3, §4, §6
- **Assumption / gap reference:** CS-04
- **Confidence:** Medium

### CMP-06: Customer Profile Service
- **Current responsibility:** Authoritative customer profile information used by servicing processes, including maintained mailing address. [Fact: SRC-01]
- **Technical owner / authoritative role:** Owner: Customer Platforms; Application Lead: Laura Tremblay, named in the evidence pack as responsible lead for Customer Profile Service/address authority. [Fact: SRC-01]
- **Relevance to the change:** Existing replacement servicing obtains delivery-address information from the maintained profile. [Fact: SRC-01]
- **Current behaviour:** Supplies maintained address synchronously to the existing servicing process (IF-06). The current replacement process establishes no independent replacement-specific address as authoritative. [Fact: SRC-01] [Constraint: CON-03] Which component calls it, and any current Digital Banking path to it, are not established. [Gap: CSG-001] Rules for an address the customer says is unsuitable are incomplete. [Gap: CS-06]
- **Impact classification:** Confirmed impact
- **Reason / evidence for classification:** The requirement needs the delivery destination currently associated with the replacement to be understandable and confirmed (RIM-07); this is the authoritative source of the maintained address that replacement uses today. Establishes consideration. Address change is out of scope.
- **Evidence source:** SRC-01 §1, §2, §3, §4, §7
- **Assumption / gap reference:** CS-06, CSG-001
- **Confidence:** Medium

### CMP-07: Enterprise Identity Service
- **Current responsibility:** Authenticates digital-banking customers and supplies established customer/session identity context. [Fact: SRC-01]
- **Technical owner / authoritative role:** Owner: Identity & Access Engineering. [Fact: SRC-01] No named lead in the evidence pack, and no source from the owning team in its register; identity interaction responsibilities are supported by Digital Banking application architecture documentation. [Fact: SRC-01] [Fact: SRC-08]
- **Relevance to the change:** Existing authenticated digital journeys depend on this service. [Fact: SRC-01]
- **Current behaviour:** Performs customer authentication; Digital Banking receives identity/session context from it (IF-07). [Fact: SRC-01] Interaction style and mechanism not established. [Gap: CSG-002]
- **Impact classification:** Potential impact
- **Reason / evidence for classification:** Whether replacement, particularly lost/stolen, needs authentication or control treatment beyond the existing session is not established (RIM-09). Impact depends on CS-05, to be addressed through control applicability.
- **Evidence source:** SRC-01 §1, §5, §9; SRC-08
- **Assumption / gap reference:** CS-05, CSG-002
- **Confidence:** Low

### CMP-08: Existing card-servicing tooling (assisted servicing)
- **Current responsibility:** Used by servicing representatives to identify customer/card, establish the replacement scenario, apply existing eligibility/restrictions, initiate an eligible replacement, obtain/use maintained delivery-address information and initiate fulfillment. [Fact: SRC-01] The evidence names it only by function ("existing card-servicing tooling"; "existing assisted-servicing tooling").
- **Technical owner / authoritative role:** Not established. [Gap: CSG-003]
- **Relevance to the change:** The existing replacement capability is available only through assisted servicing using this tooling. [Fact: SRC-01] Customers whose request cannot be completed digitally are routed to assisted servicing. [Requirement: [BR-03](../requirements/feature.md#business-rules)]
- **Current behaviour:** Executes replacement on Debit Card Management Platform through an existing enterprise servicing integration (IF-04). Can distinguish a request refused because of a servicing restriction from downstream fulfillment after acceptance. [Fact: SRC-01] That the same operation is suitable or available for direct digital invocation is not established. [Gap: CS-01]
- **Impact classification:** Potential impact
- **Reason / evidence for classification:** It remains the destination for assisted servicing (RIM-10), with no change established. Any further impact depends on CS-01 and on `[Target-state decision required]` regarding how digital requests relate to existing replacement capability.
- **Evidence source:** SRC-01 §2, §3, §6
- **Assumption / gap reference:** CSG-003, CS-01
- **Confidence:** Low

## History

- 2026-12-03: Created. CMP-01 to CMP-08 inventoried from SRC-01.
