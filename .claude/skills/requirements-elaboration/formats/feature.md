# Contract: `delivery/<CR-id>/requirements/feature.md`

The current feature-level business view for one change. Its **fields come from the applicable client feature template**, read at runtime, in the template's order. This contract defines only the wrapper, provenance and history conventions. Do not copy template guidance text into the file.

One feature per change in this lab. If the evidence suggests the change needs more than one feature, raise a discovery item rather than splitting on your own judgement.

Links are relative from `delivery/<CR-id>/requirements/`.

## Structure

```markdown
# Feature: <title, or "Title not yet established">

**Maturity:** <state> — <one-line basis, with evidence or readiness-assessment reference>
**Feature key:** F01 (workflow key, not a client identifier) · **Client identifier:** <as recorded in client evidence, or "Not yet assigned">
**Originating change request:** <CR-id> (<link to intake evidence>)
**Template:** <link to the applicable feature template>
**Last updated:** <YYYY-MM-DD>

<maturity terminology statement, if fallback states are used>

## <Each required template field, in template order>
## <Each optional or conditional template field that evidence makes applicable>

Within the fields that hold them, keep separately identifiable:
- shared business rules, keyed BR-01, BR-02, … so stories can reference them;
- high-level required behaviours, keyed FB-01, FB-02, … so stories can trace to them;
- established assumptions (client-established only) apart from open questions.

## Stories
| Story ID | Title | Maturity | Traces to (FB / BR) |
Link to user-stories.md.

## Sources
Relative links to every client source cited, and the discovery log.

## History
Dated entries for maturity transitions (with supporting evidence) and superseded
content, quoted and marked superseded with its cause (RD ID or evidence).
```

## Provenance labels

Every substantive value carries one:

- `[Client evidence: <link>]` — stated in a client artifact.
- `[Client decision: RD-nn, <role>]` — decided by a role with authority, recorded in the repository.
- `[Constraint: <link>]` — an established organizational or technical constraint, only where client evidence establishes it.
- `[Unresolved: RD-nn]` — not yet established; the text states what is unknown without guessing it.

Domain observations never appear as feature content; they live in the discovery log.

## Rules

- Required template fields always appear, even when wholly unresolved.
- Optional or conditional fields appear only where evidence makes them applicable; never with speculative content.
- Keys (FB, BR) are stable, never reused. Superseded items stay, struck through or marked superseded, with date and cause.
- A correction made for an independent review finding names the finding ID (for example `IR-001-F01`) as its cause in History. Its content is still labelled with client provenance. A review report is never a provenance source.
