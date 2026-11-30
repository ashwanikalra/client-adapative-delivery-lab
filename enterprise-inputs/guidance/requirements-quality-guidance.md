# Requirements Quality Guidance

*Applicability:* This guidance is established for moderate digital-channel enhancements. It has not been established that it applies unchanged to other change classifications.

## Requirements must be evidence-based

A requirement must come from:

- an established client artifact or standard;
- a decision made by an accountable business participant during discovery; or
- another authoritative source identified during elaboration.

Domain knowledge can prompt a question. It does not become a requirement until the client establishes it.

## Facts, decisions and unknowns must remain distinguishable

Do not silently turn an unanswered question into an assumption. Where information remains unknown, record it as an open question or an assumption requiring validation, as appropriate.

## Requirements should describe required behaviour rather than presumed design

They should normally describe what the customer or business needs to happen, not which service, API, database or application should implement it. Established organizational or technology constraints may legitimately constrain a requirement.

## Acceptance criteria must be testable

They should describe observable outcomes sufficiently clearly that product, engineering and testing can reach the same interpretation.

They should meaningfully cover, where applicable:

- success behaviour
- business-rule boundaries
- important alternative behaviour
- relevant exception/failure behaviour

Artificial Given/When/Then statements should not be created merely to increase the number of acceptance criteria.

## Avoid unnecessary duplication

A business rule shared by multiple stories does not need several subtly different versions. It may be defined at the appropriate feature/business-rule level and referenced where necessary.

## Preserve traceability

A reviewer must be able to trace:

Change request → Feature → Story → Acceptance Criteria
