# CR-2026-0147: Current-State Evidence Pack

**Provided by:** Client Delivery Lead
**Recorded:** 2026-12-03. The pack's preparation date and its author were not stated.
**Purpose:** Current-state technical assessment for digital debit-card replacement.
**Prepared for:** Aisha Rahman, Solution Architect.
**Status (as stated in the pack):** Current-state discovery complete enough for impact assessment; identified evidence gaps remain open.
**Accepted as:** the authoritative current-state input supplied for this exercise. Decision relayed 2026-12-03 by the user of this delivery workspace; the relaying role is not stated. The missing author and date are not being pursued.

This is client-provided evidence, recorded as received. It describes the current state only. It does not define a target solution. The constraints in section 7 are current-state facts and do not decide how the target solution must be structured. The evidence gaps CS-01 to CS-06 are open.

*Updated 2026-12-03:* The Client Delivery Lead has since provided a focused clarification covering CS-01, CS-02 and CS-05 (and the workflow gap CSG-004): [current-state-technical-clarification.md](current-state-technical-clarification.md). It confirms further current-state behaviour for each and states what remains open; the current status of those gaps is stated there. This pack's own text is unchanged. CS-03, CS-04 and CS-06 are not covered by the clarification.

## 1. Relevant applications, services and components

### Digital Banking Channel

- **Current responsibility:** Authenticated web/mobile banking experience and customer-facing servicing journeys.
- **Owner / technical authority:** Digital Banking Engineering.
- **Application Lead:** Marcus Lee.
- **Relevance:** Would host the customer-facing replacement journey. It currently displays the customer's debit cards but does not provide debit-card replacement.

### Digital Banking Experience API

- **Current responsibility:** Backend-for-channel services used by Digital Banking to retrieve customer/account/card information and invoke supported servicing capabilities.
- **Owner:** Digital Banking Services.
- **Engineering Lead:** Nina Patel.
- **Relevance:** Current card information used by Digital Banking flows through this layer. No replacement operation currently exists here.

### Card Servicing API

- **Current responsibility:** Enterprise servicing interface for debit-card inquiry and selected card-servicing operations.
- **Owner:** Card Technology.
- **Application Lead:** Owen Clarke.
- **Relevance:** Provides current card information and some servicing capabilities. Expected to be materially relevant because existing card status and servicing information originates behind this interface.

### Debit Card Management Platform

- **Current responsibility:** System of record for debit-card lifecycle/status and execution of established debit-card servicing actions.
- **Owner:** Card Platforms.
- **Platform Lead:** Victor Chen.
- **Relevance:** Existing replacement servicing ultimately uses this platform. Maintains authoritative card status.

### Card Fulfillment Service

- **Current responsibility:** Processes requests for physical card production and delivery.
- **Owner:** Card Operations Technology.
- **Application Lead:** Rachel Morgan.
- **Relevance:** Existing replacement processing results in a fulfillment request.

### Customer Profile Service

- **Current responsibility:** Authoritative customer profile information used by servicing processes, including maintained mailing address.
- **Owner:** Customer Platforms.
- **Application Lead:** Laura Tremblay.
- **Relevance:** Existing replacement servicing obtains delivery-address information from the maintained customer profile.

### Enterprise Identity Service

- **Current responsibility:** Authenticates digital-banking customers and supplies established customer/session identity context.
- **Owner:** Identity & Access Engineering.
- **Relevance:** Existing authenticated digital journeys depend on this service.

### Evidence authority

Component responsibilities and ownership come from the current Digital Banking/Card Servicing application catalog and architecture documentation, confirmed by responsible application/platform leads.

Relevant interaction behaviour was cross-checked against current interface specifications and targeted code analysis.

## 2. Current debit-card servicing flow

There is no current end-to-end digital self-service replacement journey.

### Card information in Digital Banking

1. Customer authenticates to Digital Banking.
2. Digital Banking uses the existing authenticated customer context.
3. Digital Banking Experience API retrieves relevant card information through Card Servicing API.
4. Card Servicing obtains authoritative debit-card information from Debit Card Management Platform.
5. Digital Banking presents appropriate card information to the customer.

The channel does not independently determine authoritative card status.

### Existing servicing eligibility

Debit Card Management Platform and established card-servicing processes are authoritative for card status and servicing restrictions.

Existing servicing rules include those confirmed by Sofia Bennett:

- card belongs to the customer;
- personal-banking relationship remains open;
- card has not already been permanently closed/replaced;
- another replacement is not already in progress;
- no servicing restriction requiring staff handling is present.

Current digital-channel code does not contain a complete duplicate implementation of those replacement rules.

### Current replacement handling

Replacement today is primarily an assisted-servicing process.

The servicing representative uses existing card-servicing tooling to:

1. identify customer/card;
2. establish replacement scenario;
3. apply existing servicing eligibility/restrictions;
4. initiate an eligible replacement;
5. obtain/use maintained delivery-address information;
6. initiate fulfillment through the existing card-management/fulfillment process.

#### Damaged card

For an eligible damaged-card replacement:

- existing card can remain active during the normal replacement period;
- an applicable servicing condition can require different treatment;
- fulfillment is initiated through the established servicing process.

#### Lost/stolen card

For an accepted lost/stolen replacement:

- existing card is made unusable as part of accepting replacement;
- replacement then progresses into the established fulfillment process.

The evidence confirms the business behaviour already supplied by Sofia Bennett.

It does not establish the internal transaction boundary between card-status change and replacement creation strongly enough to describe them as one atomic technical operation. This remains an evidence gap (CS-02).

## 3. Current interfaces and integrations

### Digital Banking Channel → Digital Banking Experience API

- **Purpose:** Retrieve servicing/customer-card information.
- **Interaction:** Synchronous request/response.
- **Current limitation:** No debit-card replacement operation is currently exposed to the channel.

### Digital Banking Experience API → Card Servicing API

- **Purpose:** Debit-card inquiry and supported servicing requests.
- **Interaction:** Synchronous service interaction.
- **Current limitation:** Existing interface supports card inquiry but does not currently expose the complete assisted replacement capability required by CR-2026-0147.

### Card Servicing API → Debit Card Management Platform

- **Purpose:** Retrieve authoritative card information and execute supported card servicing.
- **Interaction:** Synchronous service interaction for relevant existing operations.
- **Current behaviour:** Platform remains authoritative for card lifecycle/status and servicing restrictions. Exact reusable replacement operations require further interface confirmation.

### Existing assisted-servicing tooling → Debit Card Management Platform

- **Purpose:** Execute established debit-card servicing/replacement.
- **Interaction:** Existing enterprise servicing integration.
- **Current limitation:** Replacement exists for assisted servicing. This does not establish that the same operation is currently suitable or available for direct digital-channel invocation.

*Updated 2026-12-03:* The Client Delivery Lead confirms that this integration and the path in the later [technical clarification](current-state-technical-clarification.md#existing-assisted-servicing-integration) are the same: existing assisted-servicing application → Card Servicing API → Debit Card Management Platform. This section describes it generally; the clarification gives the specific path. There is no contradiction. The assisted-servicing application remains unnamed.

### Debit Card Management Platform → Card Fulfillment Service

- **Purpose:** Initiate physical replacement-card fulfillment.
- **Interaction:** Asynchronous downstream processing after an accepted servicing request.
- **Current behaviour:** Successful initiation does not mean physical card production or delivery is complete.

### Existing servicing process → Customer Profile Service

- **Purpose:** Obtain maintained customer/address information required for servicing/fulfillment.
- **Interaction:** Synchronous service interaction.
- **Current behaviour:** Replacement servicing uses maintained address. The current replacement process does not establish an independent replacement-specific address as authoritative.

### Evidence

Current interface catalog/specifications, targeted Experience API/Card Servicing code analysis and confirmation by responsible engineering/application leads.

## 4. Relevant current data movement

### Customer identity/session context

Digital Banking receives authenticated customer identity context through the established identity flow. That identity context propagates to authorized downstream servicing interactions.

### Debit-card information

Authoritative card information originates from Debit Card Management Platform and is exposed through Card Servicing and Digital Banking Experience API.

### Servicing/replacement information

In the existing assisted process, replacement scenario and servicing information pass into the card-management servicing process.

### Delivery information

Maintained customer address information is obtained from Customer Profile Service for the established fulfillment process.

### Fulfillment information

An accepted replacement produces information required for downstream physical-card fulfillment. Fulfillment continues outside the initiating servicing interaction.

Current evidence does not indicate that Digital Banking stores its own authoritative copy of card status, replacement eligibility or fulfillment status.

## 5. Current authentication and identity context

Digital Banking Channel operates within the established authenticated digital-banking session.

Established current behaviour:

- Enterprise Identity Service performs customer authentication.
- Digital Banking receives established customer identity/session context.
- Downstream Experience API interactions maintain the customer context necessary for authorized servicing calls.
- Card information returned for display is associated with the authenticated customer's banking relationship.

There is no existing digital debit-card replacement transaction.

The evidence therefore does not establish whether normal authenticated-session context alone satisfies all authentication/control expectations for replacement. That remains an applicability question for subsequent assessment (CS-05).

## 6. Relevant operational behaviour

### Synchronous servicing interactions

The existing digital card-inquiry path is synchronous.

Failures retrieving the customer's card information are handled through Digital Banking's standard servicing-error behaviour.

The channel does not reconstruct card state from locally cached information when the authoritative servicing interaction fails.

### Replacement and fulfillment

Existing assisted replacement contains two materially different concepts:

1. acceptance/initiation of the servicing request;
2. downstream physical-card fulfillment.

Fulfillment is asynchronous relative to the servicing interaction.

"Replacement request accepted" is not equivalent to "replacement card produced" or "replacement card delivered."

### Failure handling

Existing servicing tooling can distinguish a request that cannot be accepted due to a servicing restriction from downstream fulfillment processing that occurs after successful servicing acceptance.

Detailed failure/status semantics exposed by underlying replacement interfaces have not yet been completely documented for reuse outside assisted servicing.

### Operations and monitoring

Existing Card Platform and Card Fulfillment operations have production monitoring and support ownership.

There is currently no Digital Banking operational dashboard or support procedure specifically for digital debit-card replacement because that journey does not exist.

## 7. Established technical/architecture constraints

The following are supported current-state facts.

1. Authoritative card lifecycle/status remains with Debit Card Management Platform. Digital Banking must not be treated as an independent source of truth for card status.
2. Existing servicing restrictions are enforced within the established card-servicing environment. Current evidence does not support duplicating those rules as authoritative channel logic.
3. Customer Profile Service is the established authoritative source for maintained customer mailing-address information used by servicing.
4. Physical fulfillment is an existing downstream capability and is asynchronous relative to servicing initiation.
5. Digital Banking already operates through the Experience API/service layer for card information. Current channel behaviour does not directly integrate with Debit Card Management Platform.
6. There is no existing digital replacement interface exposed to Digital Banking. The existence of assisted replacement capability does not establish that an equivalent digital interface already exists.

These are current-state constraints. They do not themselves decide how the target solution must be structured.

## 8. Current-state unknowns / evidence gaps

*Recorder's note (not part of the client evidence):* All six are open. The pack does not name an owner or a specific resolution activity for any of them.

### CS-01 – Replacement operation exposure

The assisted process invokes existing replacement capability, but current interface documentation has not established which replacement operations can appropriately be consumed outside assisted-servicing tooling.

### CS-02 – Lost/stolen technical transaction boundary

Business and servicing behaviour is established: successful acceptance means the existing lost/stolen card becomes unusable.

Evidence has not established whether underlying status change and replacement creation are technically:

- one transactional operation;
- coordinated operations; or
- separate servicing actions.

No assumption should be made.

### CS-03 – Detailed servicing-restriction response information

The card platform can prevent servicing where restrictions apply.

The exact machine-consumable information currently available to distinguish relevant restriction outcomes has not been completely established.

### CS-04 – Fulfillment status visibility

Fulfillment is asynchronous.

Current evidence does not establish what fulfillment status information is available to upstream servicing consumers after initial acceptance.

### CS-05 – Authentication/control sufficiency

Existing authenticated customer context is established.

Whether replacement, particularly lost/stolen servicing, requires additional authentication or control treatment has not been established through current-state technical evidence.

### CS-06 – Delivery-address servicing behaviour

Existing assisted servicing uses the maintained customer-profile address.

The evidence pack does not establish all current operational rules for cases where the customer says that address is unsuitable for replacement delivery.

This does not change the CR-2026-0147 scope boundary that address maintenance itself is outside the replacement journey (see the accepted [feature.md — Out of scope](../../../delivery/CR-2026-0147/requirements/feature.md), RD-17).

## 9. Evidence register

| Evidence source | Authority | Supports |
|---|---|---|
| Digital Banking application architecture documentation | Existing architecture/application documentation | Channel, Experience API and identity interaction responsibilities |
| Card Servicing application architecture documentation | Existing architecture/application documentation | Card Servicing and Card Management responsibilities |
| Current service/interface specifications | Interface documentation | Existing integration relationships and interaction styles |
| Targeted Digital Banking Experience API analysis | Code/interface analysis | Current card retrieval behaviour and absence of replacement capability in that layer |
| Targeted Card Servicing interface analysis | Code/interface analysis | Existing card inquiry/service exposure and incomplete digital replacement exposure |
| Marcus Lee, Digital Banking Application Lead | Responsible engineering/application lead | Digital Banking current behaviour and ownership |
| Nina Patel, Digital Banking Services Engineering Lead | Responsible engineering/application lead | Experience API current responsibilities |
| Owen Clarke, Card Technology Application Lead | Responsible engineering/application lead | Card Servicing behaviour and interface constraints |
| Victor Chen, Card Platforms Platform Lead | Responsible engineering/application lead | Debit Card Management Platform responsibilities and card-status authority |
| Rachel Morgan, Card Operations Technology Application Lead | Responsible engineering/application lead | Existing fulfillment processing |
| Laura Tremblay, Customer Platforms Application Lead | Responsible engineering/application lead | Customer Profile Service/address authority |
| Sofia Bennett, Senior Manager, Debit Card Servicing Operations | Servicing SME | Existing servicing eligibility and damaged/lost/stolen business behaviour |
| Accepted CR-2026-0147 requirements package | Approved business source | Required business behaviour, used only to distinguish established requirement from current technical capability |

*Recorder's note (not part of the client evidence):* No source in the register covers Enterprise Identity Service from its owning team, Identity & Access Engineering. Identity interaction responsibilities are supported by the Digital Banking application architecture documentation.

## Current-state assessment position

The evidence is sufficient to identify the relevant current landscape, existing servicing path and major impact areas without inventing a target solution.

CS-01 through CS-06 remain genuine evidence gaps and should stay visible until the appropriate subsequent investigation resolves them.
