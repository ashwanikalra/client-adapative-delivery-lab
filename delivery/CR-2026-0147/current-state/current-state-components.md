# Current-State Components (Working): CR-2026-0147

> Working artifact of the current-state-impact workflow. Not a client artifact and not the
> Solution Design impacted-component inventory. Describes current components only.

**Last updated:** 2026-12-04

CMP keys are workflow keys, not client system identifiers. Component names are as the evidence gives them. SRC, CON, RIM and CSG keys refer to [current-state-assessment.md](current-state-assessment.md); CS-nn are client gap IDs.

> The classification, impact, confidence and readiness terms below are owned by the current-state-impact workflow. They are not client-defined policy or terminology.

Named leads below are recorded as the evidence pack names them: people who confirmed current-state evidence for their systems. Of these, only Owen Clarke (Card Servicing API matters) and Victor Chen (Card Platform matters) are designated technical representatives for CR-2026-0147, each authoritative for their existing system and neither the end-to-end Solution Architect or architecture approver. The others are recorded as evidence sources and responsible system leads only ([SRC-08](../../../enterprise-inputs/changes/CR-2026-0147/solution-assessment-participants.md)).

## Summary

| Key | Name | Impact classification | Confidence | Gaps |
|---|---|---|---|---|
| CMP-01 | Digital Banking Channel | Confirmed impact | High | CS-05, CSG-004 |
| CMP-02 | Digital Banking Experience API | Confirmed impact | High | CS-01, CS-05, CSG-001 |
| CMP-03 | Card Servicing API | Confirmed impact | High | CS-01, CS-03, CS-05, CSG-004 |
| CMP-04 | Debit Card Management Platform | Confirmed impact | High | CS-01, CS-02, CS-03, CSG-004 |
| CMP-05 | Card Fulfillment Service | Potential impact | Medium | CS-04 |
| CMP-06 | Customer Profile Service | Confirmed impact | Medium | CS-06, CSG-001 |
| CMP-07 | Enterprise Identity Service | Potential impact | Low | CS-05, CSG-002 |
| CMP-08 | Existing card-servicing tooling (assisted servicing) | Potential impact | Low | CSG-003, CS-01, CS-02 |

## Components

### CMP-01: Digital Banking Channel
- **Current responsibility:** Authenticated web/mobile banking experience and customer-facing servicing journeys. [Fact: SRC-01]
- **Technical owner / authoritative role:** Owner / technical authority: Digital Banking Engineering; Application Lead: Marcus Lee, named in the evidence pack as responsible lead for Digital Banking current behaviour and ownership. [Fact: SRC-01]
- **Relevance to the change:** The evidence records that it "would host the customer-facing replacement journey". [Fact: SRC-01] The accepted scope places the capability in the existing authenticated digital-banking experience. [Requirement: [FB-01](../requirements/feature.md#high-level-functional-requirements)]
- **Current behaviour:** Displays the customer's debit cards; does not provide debit-card replacement. Does not independently determine authoritative card status and holds no authoritative copy of card status, eligibility or fulfillment status. Handles card-retrieval failures through standard servicing-error behaviour without reconstructing state from cache. Operates within the established authenticated session. [Fact: SRC-01] No Digital Banking operational dashboard or support procedure exists for digital replacement. [Fact: SRC-01]
- **Impact classification:** Confirmed impact
- **Reason / evidence for classification:** The accepted requirement needs a replacement journey in authenticated digital banking; this component is that experience and has no replacement journey today (RIM-01). Establishes change.
- **Evidence source:** SRC-01 §1, §2, §4, §5, §6; SRC-13; SRC-14 (AC16, AC17)
- **Assumption / gap reference:** CS-05 (authentication/control sufficiency); CSG-004 (outcome information available to a digital consumer, which affects what the journey can tell the customer, including under F01-S01-AC16 and AC17, RIM-11)
- **Confidence:** High

### CMP-02: Digital Banking Experience API
- **Current responsibility:** Backend-for-channel services used by Digital Banking to retrieve customer/account/card information and invoke supported servicing capabilities. [Fact: SRC-01]
- **Technical owner / authoritative role:** Owner: Digital Banking Services; Engineering Lead: Nina Patel, named in the evidence pack as responsible lead for Experience API current responsibilities. [Fact: SRC-01]
- **Relevance to the change:** Current card information used by Digital Banking flows through this layer; Digital Banking operates through it for card information [Constraint: CON-05]. [Fact: SRC-01]
- **Current behaviour:** Retrieves card information through Card Servicing API (IF-02) and maintains the customer context necessary for authorized servicing calls. No replacement operation currently exists here. [Fact: SRC-01] Has card-inquiry access but no approved consumer access to the replacement operations; authenticated customer/session identity context is available to it. [Fact: SRC-25] The existing authenticated Digital Banking environment can provide authenticated customer identity, the selected card's identification, a customer-selected replacement reason and an identifiable digital-channel origin, but the digital session "does not, by itself, establish that the consumer has been approved to perform replacement servicing". [Fact: SRC-26] (SOI-01 authorities; no Digital Banking representative named) No current interaction with Customer Profile Service is established. [Gap: CSG-001]
- **Impact classification:** Confirmed impact
- **Reason / evidence for classification:** The requirement for the customer to identify their card (RIM-02) relies on card information that currently reaches the channel only through this layer. Establishes consideration. Whether it changes is a `[Target-state decision required]`.
- **Evidence source:** SRC-01 §1, §2, §3, §5, §7; SRC-25 §1, §3; SRC-26 SOI-01
- **Assumption / gap reference:** CS-01, CS-05 (consumer authorization conditions), CSG-001
- **Confidence:** High

### CMP-03: Card Servicing API
- **Current responsibility:** Enterprise servicing interface for debit-card inquiry and selected card-servicing operations. [Fact: SRC-01]
- **Technical owner / authoritative role:** Owner: Card Technology; Application Lead: Owen Clarke, named in the evidence pack as responsible lead for Card Servicing behaviour and interface constraints. [Fact: SRC-01] Owen Clarke is the designated technical representative for Card Servicing API matters in CR-2026-0147, authoritative for this existing system; not the end-to-end Solution Architect or architecture approver. [Fact: SRC-08]
- **Relevance to the change:** Provides current card information and some servicing capabilities; "expected to be materially relevant because existing card status and servicing information originates behind this interface". [Fact: SRC-01] The existing replacement operations are implemented behind it. [Fact: SRC-25] (Owen Clarke)
- **Current behaviour:** Obtains authoritative card information from Debit Card Management Platform (IF-03). Supports card inquiry but does not currently expose the complete assisted replacement capability to the Experience API (IF-02 limitation). [Fact: SRC-01] Exposes card inquiry to authorized enterprise consumers including the Experience API, and the four replacement operations (eligibility assessment, damaged-card replacement, lost/stolen-card replacement, replacement request inquiry) to the assisted-servicing application (IF-08). Access to replacement operations is restricted to approved servicing consumers [Constraint: CON-09]. The operations assume servicing context that differs from Digital Banking's authenticated customer context. Its replacement outcome model has four broad categories and is designed around assisted servicing. [Fact: SRC-25] Owen Clarke states that its current contract and consumer-access arrangements are not sufficient to support CR-2026-0147 directly from Digital Banking without further work, and that digital consumption would require enhancement or adaptation of its consumer-facing contract and servicing-context handling; the client records this as "a confirmed current capability gap, not a decision about how the target architecture should address it". [Fact: SRC-25] The operations require servicing context: customer identity, card identity, replacement reason, servicing authorization context, servicing origin and delivery information (SOI-01 authorities). They do not inherently require a human employee to initiate replacement, but the current consumer contract and authorization arrangements were established for assisted-servicing applications and "are not currently sufficient for Digital Banking consumption" (Owen Clarke). The outcome categories "can be made available as distinct outcomes to an appropriately authorized digital consumer through the servicing interface", with the precise contract and permitted supporting information not finalized (Owen Clarke). Replacement-request inquiry cannot always establish the complete outcome of a lost/stolen partial failure, "a confirmed limitation of the existing capability" (Owen Clarke and Victor Chen). [Fact: SRC-26] The client states reuse through the existing interface is technically feasible subject to contract and authorization changes, and that this "does not constitute approval of a particular target design". [Fact: SRC-26]
- **Impact classification:** Confirmed impact
- **Reason / evidence for classification:** Card identification (RIM-02) and authoritative eligibility (RIM-03) currently depend on information obtained through this interface, and the replacement operations sit behind it. Establishes consideration. The designated representative's statement establishes that digital consumption of the existing interface would need further work; whether the target state uses it is a `[Target-state decision required]`, so this entry does not record change as established.
- **Evidence source:** SRC-01 §1, §2, §3; SRC-25 §1, §4; SRC-26 SOI-01, SOI-02; SRC-08
- **Assumption / gap reference:** CS-01, CS-03, CS-05 (consumer authorization conditions), CSG-004
- **Confidence:** High

### CMP-04: Debit Card Management Platform
- **Current responsibility:** System of record for debit-card lifecycle/status and execution of established debit-card servicing actions. [Fact: SRC-01]
- **Technical owner / authoritative role:** Owner: Card Platforms; Platform Lead: Victor Chen, named in the evidence pack as responsible lead for platform responsibilities and card-status authority. [Fact: SRC-01] Victor Chen is the designated technical representative for Card Platform matters in CR-2026-0147, authoritative for this existing system; not the end-to-end Solution Architect or architecture approver. [Fact: SRC-08]
- **Relevance to the change:** Existing replacement servicing ultimately uses this platform; it maintains authoritative card status. [Fact: SRC-01]
- **Current behaviour:** Authoritative, with established card-servicing processes, for card status and servicing restrictions [Constraint: CON-01] [Constraint: CON-02]. Supports replacement eligibility assessment, damaged-card replacement, lost/stolen-card replacement (including treatment of the existing card) and replacement request inquiry, currently used through the assisted-servicing environment via Card Servicing API (IF-08, IF-03). [Fact: SRC-25] (Owen Clarke and Victor Chen) Damaged: existing card can remain active during the normal replacement period unless an applicable servicing condition requires otherwise. Lost/stolen: existing card made unusable as part of accepting replacement. Initiates fulfillment asynchronously (IF-05). [Fact: SRC-01] Lost/stolen replacement is a coordinated servicing operation, not one database transaction: evaluate servicing conditions, move the card to a status preventing normal use, accept the replacement request, initiate fulfillment separately. It does not return successful acceptance unless the card has been made unusable. If the card is made unusable but acceptance cannot complete, the card stays unusable, success is not reported, and the assisted process directs the case for operational follow-up without automatically restoring the card. [Fact: SRC-25] (Victor Chen) The platform supports the established damaged, lost and stolen replacement operations "without requiring a new core replacement capability"; Accepted is returned during the initiating servicing interaction, distinct from asynchronous fulfillment; where card-status change succeeds but acceptance fails, the case requires operational follow-up. [Fact: SRC-26] (Victor Chen) A consumer cannot reliably determine the final card status from the replacement outcome alone, and "The authoritative card status remains with the Debit Card Management Platform." [Fact: SRC-26] (SOI-02 authorities) Detailed recovery handling and intermediate statuses are not completely documented. [Gap: CS-02] Card Platform operations have production monitoring and support ownership. [Fact: SRC-01]
- **Impact classification:** Confirmed impact
- **Reason / evidence for classification:** Eligibility (RIM-03), lost/stolen card treatment (RIM-05), damaged-card treatment (RIM-06) and the card status the customer is told after a lost/stolen partial failure (RIM-11) rest on status and restrictions held authoritatively here. Establishes consideration. Victor Chen states the established operations need no new core replacement capability; whether and how the platform is otherwise affected is a `[Target-state decision required]` dependent on CS-01 and CS-02.
- **Evidence source:** SRC-01 §1, §2, §3, §6, §7; SRC-02 RD-11; SRC-25 §1, §2, §4; SRC-26 SOI-01, SOI-02; SRC-08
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
- **Current behaviour:** Supplies maintained address synchronously to the existing servicing process (IF-06). The current replacement process establishes no independent replacement-specific address as authoritative. [Fact: SRC-01] [Constraint: CON-03] The replacement process requires delivery-address information, which the current assisted-servicing process obtains from the maintained customer profile; the replacement operation does not require the customer to enter a new address. [Fact: SRC-26] (SOI-01 authorities) Which component calls it, and any current Digital Banking path to it, are not established. [Gap: CSG-001] Rules for an address the customer says is unsuitable are incomplete; SRC-26 states the rules for an unsuitable or unavailable maintained address "remain a servicing consideration". [Gap: CS-06]
- **Impact classification:** Confirmed impact
- **Reason / evidence for classification:** The requirement needs the delivery destination currently associated with the replacement to be understandable and confirmed (RIM-07); this is the authoritative source of the maintained address that replacement uses today. Establishes consideration. Address change is out of scope.
- **Evidence source:** SRC-01 §1, §2, §3, §4, §7; SRC-26 SOI-01
- **Assumption / gap reference:** CS-06, CSG-001
- **Confidence:** Medium

### CMP-07: Enterprise Identity Service
- **Current responsibility:** Authenticates digital-banking customers and supplies established customer/session identity context. [Fact: SRC-01]
- **Technical owner / authoritative role:** Owner: Identity & Access Engineering. [Fact: SRC-01] No named lead in the evidence pack, and no source from the owning team in its register; identity interaction responsibilities are supported by Digital Banking application architecture documentation. [Fact: SRC-01] [Fact: SRC-08]
- **Relevance to the change:** Existing authenticated digital journeys depend on this service. [Fact: SRC-01]
- **Current behaviour:** Performs customer authentication; Digital Banking receives identity/session context from it (IF-07). [Fact: SRC-01] Interaction style and mechanism not established. [Gap: CSG-002] Identity & Access Engineering (representative not named) states that Digital Banking uses "the established enterprise customer-authentication service", that authenticated customer/session identity context is available to the Experience API, and that the existing identity framework supports additional customer verification for selected sensitive servicing activities, not automatically applied to every transaction and not thereby required for this change. [Fact: SRC-25] SRC-25 does not name the service or framework; this entry does not equate them with CMP-07 beyond SRC-01.
- **Impact classification:** Potential impact
- **Reason / evidence for classification:** Whether replacement, particularly lost/stolen, needs authentication or control treatment beyond the existing session is not established (RIM-09). Preliminary control input, which is not approval, says the session alone "has not been approved as sufficient" for lost and stolen. SOI-04 preliminary guidance, also not approval, says additional verification is not to be assumed mandatory for every scenario nor the session sufficient for all, and that architecture-review agreement on a conditional verification requirement "has not yet been granted" (SRC-26). Impact depends on CS-05, to be addressed through formal control assessment.
- **Evidence source:** SRC-01 §1, §5, §9; SRC-08; SRC-25 §3; SRC-26 SOI-04
- **Assumption / gap reference:** CS-05, CSG-002
- **Confidence:** Low

### CMP-08: Existing card-servicing tooling (assisted servicing)
- **Current responsibility:** Used by servicing representatives to identify customer/card, establish the replacement scenario, apply existing eligibility/restrictions, initiate an eligible replacement, obtain/use maintained delivery-address information and initiate fulfillment. [Fact: SRC-01] The evidence names it only by function ("existing card-servicing tooling"; "existing assisted-servicing tooling"). SRC-25 calls it "the assisted-servicing application" and states it "remains unnamed". [Fact: SRC-25]
- **Technical owner / authoritative role:** Not established. [Gap: CSG-003]
- **Relevance to the change:** The existing replacement capability is available only through assisted servicing using this tooling. [Fact: SRC-01] Customers whose request cannot be completed digitally are routed to assisted servicing. [Requirement: [BR-03](../requirements/feature.md#business-rules)]
- **Current behaviour:** Executes replacement through an existing enterprise servicing integration [Fact: SRC-01]: the path is assisted-servicing application → Card Servicing API → Debit Card Management Platform (IF-08, IF-03) [Fact: SRC-25]. It is the approved consumer of the four replacement operations and supplies the servicing context they assume; it receives the four outcome categories, including staff-oriented operational information for some restrictions. [Fact: SRC-25] Can distinguish a request refused because of a servicing restriction from downstream fulfillment after acceptance. [Fact: SRC-01] The current assisted process directs lost/stolen partial-failure cases for operational follow-up. [Fact: SRC-25] The current consumer contract and authorization arrangements of the replacement operations were established for assisted-servicing applications. [Fact: SRC-26] (Owen Clarke) The assisted-servicing process refers cases where the card has been made unusable, acceptance could not complete, or the final outcome requires investigation to Card Servicing Operations for investigation and servicing follow-up [Fact: SRC-26] (SOI-02 authorities), and the existing operational process supports escalation there [Fact: SRC-26] (Sofia Bennett). How cases are referred is not established. [Gap: CS-02] That the same operation is suitable or available for direct digital invocation is not established. [Gap: CS-01]
- **Impact classification:** Potential impact
- **Reason / evidence for classification:** It remains the destination for assisted servicing (RIM-10, including AC14 and AC16 guidance), with no change established. Any further impact depends on CS-01 and on `[Target-state decision required]` regarding how digital requests relate to existing replacement capability.
- **Evidence source:** SRC-01 §2, §3, §6; SRC-25 §1, §2, §4, Follow-up confirmations; SRC-26 SOI-01, SOI-02, SOI-03
- **Assumption / gap reference:** CSG-003, CS-01, CS-02
- **Confidence:** Low

## History

- 2026-12-03: Created. CMP-01 to CMP-08 inventoried from SRC-01.
- 2026-12-03 (Resume pass): CMP-02, CMP-03, CMP-04, CMP-07 and CMP-08 updated from SRC-25 and the SRC-08 designation of Owen Clarke and Victor Chen. Impact classifications unchanged. CMP-03 confidence raised from Medium to High: its relevance is now stated directly by the designated representative (SRC-25), not only as "expected". CSG-005 linked to CMP-04. IF-04 references replaced by IF-08 and IF-03.
  - *Superseded:* lead note "The client has not stated that they are the designated application/engineering representatives for this solution assessment" (cause: SRC-08 update).
  - *Superseded (CMP-03):* "Exact reusable replacement operations require further interface confirmation. [Fact: SRC-01]"; reason "The source qualifies material relevance as 'expected'; what replacement capability it can expose is not established."; Confidence "Medium" (cause: SRC-25 §1).
  - *Superseded (CMP-04):* "Executes assisted replacement via IF-04." and "Transaction boundary for lost/stolen not established. [Gap: CS-02]" (cause: SRC-25 §2 and path confirmation).
  - *Superseded (CMP-08):* "Executes replacement on Debit Card Management Platform through an existing enterprise servicing integration (IF-04)." (cause: path confirmation, SRC-25).
- 2026-12-04 (third Resume pass): CMP-01, CMP-02, CMP-03, CMP-04, CMP-06, CMP-07 and CMP-08 updated from SRC-26 (solution-design-clarification.md). Impact classifications and confidence unchanged. CSG-005 is resolved by F01-S01-AC16 and AC17 and removed from CMP-01 and CMP-04; CMP-01 now references CSG-004 for RIM-11. CS-05 added to CMP-02 and CMP-03 (consumer authorization conditions); CS-02 added to CMP-08 (exception referral).
  - *Superseded (CMP-01 gaps):* "CS-05 (authentication/control sufficiency); CSG-005 (requirements treatment of the lost/stolen partial-failure case, which affects what the journey tells the customer)"; Summary gaps "CS-05, CSG-005" (cause: CSG-005 resolved).
  - *Superseded (CMP-04):* "Requirements treatment of that partial-failure case is not established. [Gap: CSG-005]"; reason "Eligibility (RIM-03), lost/stolen card treatment (RIM-05) and damaged-card treatment (RIM-06) rest on status and restrictions held authoritatively here. Establishes consideration. Whether and how it changes is a `[Target-state decision required]` dependent on CS-01 and CS-02."; gaps "CS-01, CS-02, CS-03, CSG-004, CSG-005" (cause: SRC-26; CSG-005 resolved).
  - *Superseded (Summary gaps):* CMP-02 "CS-01, CSG-001"; CMP-03 "CS-01, CS-03, CSG-004"; CMP-08 "CSG-003, CS-01".
