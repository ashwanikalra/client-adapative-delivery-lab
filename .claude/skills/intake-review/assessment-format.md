# Format: `delivery/<CR-id>/intake-readiness-assessment.md`

This is the **current** readiness assessment for one change. Write it for the audience named in the client's intake review guidance; if none is named, write it for the delivery lead, business owner, business analyst and intake team. Clarification history belongs in the clarification log. Refer to clarification IDs here rather than copying the log.

Links to sources are relative from `delivery/<CR-id>/`, for example `../../enterprise-inputs/...`.

A file conforms to this contract only if it has the header fields and the numbered sections below, in this order.

## Structure

```markdown
# Intake Readiness Assessment: <CR-id>

**Request:** <title as recorded in the intake>
**Classification:** <as recorded, or "Not recorded">
**Recorded status:** <as recorded>
**Review status:** Complete | Awaiting clarification (<blocking and potentially blocking IDs>) | Blocked: governing criteria unavailable or unresolved (<EG clarification IDs>)
**Last updated:** <YYYY-MM-DD>
**Audience:** <from client guidance>

## Sources
| Ref | Source (relative link) | Type | Applicability |
Short refs (for example CR, TPL, IRS) used for citations throughout. Then list any
client material you considered but did not apply, with the reason.
Then a legend for the evidence labels: Client evidence, Unresolved, Domain observation.

## 1. Readiness conclusion
Complete: one statement of the readiness conclusion, including any conditions.
Awaiting clarification: one statement of the provisional position, naming the
blocking clarification IDs it depends on. Do not present it as settled.
Either way, answer each part of the client's overall readiness test, if one is defined.
Client position: record any readiness position stated in the client evidence, and
whether this assessment agrees with it. If it disagrees, show both positions and
reference the reconciliation clarification.
Blocked: no conclusion. State that readiness cannot be assessed, why, the governing
information needed, and the clarification IDs.

## 2. Readiness criteria
| # | Criterion (client wording) | Result | Evidence and notes | Clarifications |
Blocked: omit the table. State that the criteria are unavailable or unresolved.

## 3. Classification check
The recorded classification compared with the client's classification material, and
any client rule on when to revisit it. Blocked by classification: state what does not map.

## 4. Observations
One subsection per category in use. Say explicitly when a category has no entries,
and what was checked.
| ID | Observation | Source | Blocking / progressive | Action and owner | Clarifications |
Introduce domain observations as not established client fact. Enterprise guidance
gaps/conflicts always appear here when present.

## 5. Actions and owners
Required actions, including recommended upstream client-artifact updates and whether
each is recorded yet. These are recommendations only, since this skill does not write
client artifacts; reference the clarification ID that tracks each one. Give each
action an owner role (or a person established by client evidence) and say when it is
needed.

## 6. Carried forward
Entry conditions and their state, open items, non-blocking clarification IDs still
open (each with the activity it is carried forward to), and expectations for later
activities set out in the client material.

## 7. Assessment history
Dated entries for changes to the review status, conclusion or criterion results.
Quote each superseded position and mark it superseded. Reference the clarification ID
or evidence that caused the change.
```

## Rules

- **Review status** follows the review-status rule in [SKILL.md](SKILL.md#review-status). `Complete` is correct when the readiness determination is supported and no open clarification is needed to determine readiness. Open non-blocking clarifications do not prevent `Complete`; list them in section 6. `Awaiting clarification` lists only Blocking and Potentially blocking IDs.

- **Fallback terminology.** If sections 2 or 4 use this workflow's fallback result terms or categories, put this statement immediately before the first such use:
  > The terminology below is owned by the intake-review workflow for organizing the review. It is not client-defined policy or classification.
- IDs (SF-1, UR-3, EG-1, …) are stable. Never renumber or reuse them. Mark an item resolved, with its reason, rather than deleting it.
- Quote client wording for criteria and evidence, and do not paraphrase it into stronger claims.
- A result changed by new evidence keeps a short note of its earlier status, or a pointer to the history entry.
