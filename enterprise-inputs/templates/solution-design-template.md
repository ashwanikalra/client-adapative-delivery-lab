# Solution Design Template

Provided by the Client Delivery Lead as part of the Solution Assessment & Design process.

*Applicability:* This template is established for Moderate digital-channel enhancements. It has not been established that it applies unchanged to other change classifications.

Related: [Solution Assessment Entry Standard](../standards/solution-assessment-entry-standard.md), [Solution Design Standard](../standards/solution-design-standard.md), [Solution Readiness Standard](../standards/solution-readiness-standard.md), [Solution Assessment Participants Guidance](../guidance/solution-assessment-participants-guidance.md).

## Document structure

For a Moderate digital-channel enhancement, the standard Solution Design document has the following structure.

### 1. Document control

**Required.**
Change reference, design owner, version, status, review history and approvals.

### 2. Executive / solution summary

**Required.**
Concise description of the change and proposed solution. A reviewer should understand the overall approach without reading the entire document.

### 3. Business context and objectives

**Required.**
Business problem, intended outcome and relevant context carried forward from accepted business artifacts.
Do not reinterpret the business requirement.

### 4. Scope and exclusions

**Required.**
Solution scope and established exclusions.
Identify any material difference from accepted business scope.

### 5. Requirements and traceability

**Required.**
Identify requirements being satisfied and significant requirements-to-solution relationships.
Individual acceptance criteria do not need to be duplicated throughout the architecture document.

### 6. Current-state context

**Required.**
Relevant existing applications, services, integrations and current behaviour necessary to understand the proposed change.

### 7. Proposed solution

**Required.**
Target solution behaviour and responsibilities of the major participating components.

### 8. Solution architecture diagrams

**Required.**
Appropriate diagrams showing the proposed solution and relevant interactions.

### 9. Component impacts

**Required.**
Existing components changed, new components where applicable, responsibilities and significant impacts.

### 10. Integration and interface impacts

**Required where applicable.**
Interfaces used, introduced or materially changed, including interaction purpose and significant behaviour.

### 11. Data considerations and flows

**Required where applicable.**
Significant data involved, movement between components, storage implications and sensitive-data considerations known at this stage.

### 12. Identity and access considerations

**Required where applicable.**
Relevant authentication, authorization and identity-context impacts.

### 13. Non-functional requirements

**Required.**
Applicable availability, performance, resilience, scalability, accessibility, supportability or other NFR considerations at the level relevant to architecture.

### 14. Security, privacy and control considerations

**Required.**
Known considerations, applicability questions and items requiring specialist assessment.
The architect does not manufacture control conclusions.

### 15. Operational and support considerations

**Required.**
Significant logging, monitoring, support, failure/recovery and operational impacts known at design time.

### 16. Dependencies

**Required.**
Systems, teams, services, initiatives or decisions on which the solution depends.

### 17. Assumptions and constraints

**Required.**
Explicit assumptions and established constraints.
Keep assumptions and constraints distinguishable.

### 18. Alternatives considered

**Required for material design choices.**
Meaningful alternatives and why the recommended direction was selected.
Artificial alternatives are not required for trivial decisions.

### 19. Architecture decisions

**Required.**
Material decisions established through solution assessment, with rationale.

### 20. Risks, issues and open questions

**Required.**
Unresolved matters, impact, ownership where established and expected resolution activity.

### 21. Delivery considerations

**Required where applicable.**
Significant sequencing, migration, coexistence or rollout considerations visible at architecture stage.
This is not the detailed delivery plan.

### 22. Supporting references

**Required.**
Links/references to originating request, requirements, diagrams, decision records and other authoritative inputs.

### 23. Review and approval

**Required.**
Reviewers, review outcome, conditions and final architecture approval status.

### Sections that are not applicable

A required section that is genuinely not applicable should normally state "Not applicable" with a brief reason rather than disappearing.

## Supporting outputs

For a Moderate change, the Solution Design document is the primary artifact and normally has supporting outputs.

### Architecture diagrams

**Required.**
No particular diagram notation is mandated as long as it is understandable and consistent with architecture conventions.

The minimum diagram set has been stated for a specific change only (see the change's records under `enterprise-inputs/changes/<CR-id>/`). The client has not stated a general minimum for all Moderate changes.

### Impacted-component / dependency inventory

**Required.**
Should identify:

- impacted component/service;
- nature of impact;
- responsible application/team where known;
- dependency relationship;
- unresolved ownership where applicable.

This may exist as a section/table inside the Solution Design rather than a separate artifact.

### Interface inventory

**Conditionally required.**
Where existing interfaces are materially used or changed, or new interfaces are introduced, identify them.
Full interface specifications are not automatically required at architecture stage.

### Architecture Decision Records

**Conditionally required.**
Significant decisions with value beyond the immediate Solution Design, or decisions future teams need independently, may use separate Architecture Decision Records.
Routine local decisions may remain in the Solution Design architecture-decisions section.

### Requirements traceability

**Required.**
The solution must provide enough traceability to demonstrate how it addresses the accepted feature, stories and important business requirements.
