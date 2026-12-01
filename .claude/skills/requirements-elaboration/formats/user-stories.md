# Contract: `delivery/<CR-id>/requirements/user-stories.md`

All current stories for the feature, in one file. Do not create one file per story. Each story's **fields come from the applicable client user story template**, read at runtime, in the template's order. This contract defines only the wrapper, identifiers, provenance and history conventions. Do not copy template guidance text into the file.

Links are relative from `delivery/<CR-id>/requirements/`. Provenance labels are those defined in [feature.md](feature.md).

## Structure

```markdown
# User Stories: <CR-id>

**Feature:** [F01](feature.md) · **Template:** <link to the applicable story template>
**Last updated:** <YYYY-MM-DD>

<maturity terminology statement, if fallback states are used>

## Summary
| Story ID | Title | Maturity | Traces to (FB / BR) | Open items |

## F01-S01: <title>

**Maturity:** <state> — <basis>
**Client identifier:** <as recorded, or "Not yet assigned"> · **Related feature:** [F01](feature.md) · **Traces to:** FB-nn

### <Each required template field, in template order>
### <Each optional or conditional field that evidence makes applicable>

Acceptance criteria: numbered F01-S01-AC1, AC2, …, each citing its evidence or decision.
Shared rules referenced as BR-nn, not restated.
Unknown behaviour: "Unresolved acceptance area: <what is unknown> [Unresolved: RD-nn]" — never a criterion.

### History
Dated entries: maturity transitions with their basis; superseded content quoted and marked
superseded with its cause.
```

## Rules

- Story IDs (`F01-S01`, …) and acceptance-criterion numbers are stable workflow keys, never renumbered or reused. Record any client identifier alongside.
- A story exists only for behaviour that client evidence establishes. It may be partly unresolved; a story whose behaviour is wholly unknown is not created, and the gap stays in the discovery log.
- Acceptance criteria describe observable, testable behaviour from evidence; they are not padded to reach a count.
- A withdrawn or superseded story or criterion stays in the file, marked as such with date and cause, and is excluded from the Summary's current set.
- A correction made for an independent review finding names the finding ID as its cause in History, as in [feature.md](feature.md).
