# Solution Design Standard and Architecture Review Guidance

Provided by the Client Delivery Lead as part of the Solution Assessment & Design process. The client titled this material "Solution Design Standard and Architecture Review Guidance". It is kept as one document under `standards/` because the client named it a standard.

*Applicability:* Provided as part of the Solution Assessment & Design process established for Moderate digital-channel enhancements. It has not been established that it applies unchanged to other change classifications.

Related: [Solution Design Template](../templates/solution-design-template.md), [Solution Readiness Standard](solution-readiness-standard.md).

## Evidence and authority

The design must distinguish among:

- established current-state facts;
- accepted business requirements;
- architectural assumptions;
- proposed design decisions;
- unresolved questions.

An architect must not convert an assumption into a current-state fact merely because it makes the proposed design plausible.

If existing component behaviour is unknown, investigate it or record the uncertainty.

## Requirements remain authoritative for business intent

The architect can identify that a requirement creates technical difficulty or conflicts with an existing constraint.

The architect cannot silently rewrite a requirement to make the solution easier.

Where design discovery requires a business decision to change, it must return through the appropriate business authority. That authority is the change's accountable business owner, recorded per change under `enterprise-inputs/changes/<CR-id>/`.

## Current-state evidence

Existing systems should be described from authoritative architecture/application information or from people accountable for those systems.

Plausible assumptions about how an application probably behaves are not sufficient evidence for an architecture decision.

## Assumptions

Material assumptions should record:

- the assumption;
- why it is currently necessary;
- impact if it proves false;
- who or what activity is expected to validate it, where known.

## Alternatives and decisions

For a material architecture choice, document:

- the decision being made;
- viable alternatives seriously considered;
- important trade-offs;
- selected direction;
- rationale.

The process expects genuine decisions, not retrospective justification for a preselected solution.

## Unknowns

Unknowns remain visible.

They should not be replaced with plausible technical answers merely to make a document appear complete.

An open item may progress beyond architecture if it does not invalidate the proposed architecture and an appropriate later owner/activity exists.

## Level of technical detail

The architecture should contain enough detail for reviewers to determine whether the proposed architecture is:

- feasible;
- coherent with the existing environment and standards;
- sufficiently understood for engineering to proceed without rediscovering the fundamental solution.

Architecture-stage design does not normally require:

- class-level design;
- complete source-level behaviour;
- every API field;
- detailed database schema;
- exhaustive error codes;
- deployment scripts;
- detailed test cases.

Those belong later unless a specific detail is necessary to validate an architecture decision.
