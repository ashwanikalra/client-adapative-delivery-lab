# Solution Readiness / Exit Criteria Standard

Provided by the Client Delivery Lead as part of the Solution Assessment & Design process.

*Applicability:* This standard is established for Moderate digital-channel enhancements. It has not been established that it applies unchanged to other change classifications.

Before architecture approval, sufficient confidence is expected in the following areas.

## Business alignment

- Solution demonstrably addresses the accepted requirements.
- No material requirement has been silently changed.
- Material design-driven business decisions have been resolved through the appropriate business authority.

## Architecture

- Impacted systems and major responsibilities are understood.
- Significant integrations and data flows are understood.
- Material architecture decisions have been made.
- Relevant alternatives have been considered.
- Applicable enterprise architecture constraints are satisfied or exceptions are explicitly being handled.

## Feasibility

- There is no known technical issue making the proposed solution fundamentally infeasible.
- Important dependencies are identified.
- Material assumptions that could invalidate the architecture are either validated or explicitly treated as approval conditions/open risks.

## Controls

Not every downstream control assessment must necessarily be completed before architecture review.

The architecture must establish that:

- material security/privacy/control considerations are sufficiently identified to determine required follow-up;
- no known control issue already invalidates the proposed design;
- unresolved control matters remain explicit.

## Operational viability

Major support, failure handling, resilience and operational implications must be understood sufficiently to establish that the design can operate in the environment.

## Open items

Architecture approval does not require zero open items.

Items may legitimately remain for:

- detailed API/interface design;
- low-level engineering design;
- precise monitoring configuration;
- detailed operational procedures;
- test design;
- implementation sequencing details;
- UX refinements that do not alter architecture;
- control evidence or subsequent assessment activity already identified.

An item cannot remain unresolved if it could reasonably cause the organization to choose a fundamentally different architecture.
