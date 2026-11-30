# Format: `delivery/<CR-id>/intake-review-clarifications.md`

This log maintains the clarification lifecycle for one change's intake review. Each question and its answer stay together. The log is **workflow evidence**. It records what was asked, what was answered and where that answer is held in the repository, and what followed. It is never the only authoritative source of a client fact: client answers live in `enterprise-inputs/`, and the log cites them.

A file conforms to this contract only if it has the header, the summary table, and entries with the fields below.

## Structure

```markdown
# Intake Review Clarifications: <CR-id>

**Last updated:** <YYYY-MM-DD>

## Summary
| ID | Question (short) | Blocking | Status | Respondent / action owner |

## C-01: <short title>

- **Question:** <the single, focused question>
- **Why raised:** <the gap or need>
- **Category:** <client category, or the fallback category with its assessment ID, for example SF-2.
  Review-process items: "Enterprise guidance gap/conflict" or "Client position discrepancy">
- **Evidence / source:** <repository refs; for a domain observation, "domain observation, not client fact">
- **Governing information needed:** <for enterprise guidance gaps/conflicts only: what criteria or guidance is missing or conflicting, and the sources checked>
- **Blocking:** Blocking | Potentially blocking | Non-blocking
- **Respondent / action owner:** <role; a person only if client evidence assigns them; or "authority not defined in client guidance">
- **Coordination:** <role, if one is defined>
- **Status:** Open | Answered | Superseded | Withdrawn
- **Raised:** <YYYY-MM-DD>
- **Client response:** <recorded faithfully from the repository file; "None yet" while open>
- **Response source:** <repository file path, the respondent and their capacity as recorded there, and the date>
- **Decision / action:** <what the response establishes or requires>
- **Recommended upstream update:** <client artifact and the change recommended, and whether it is recorded in the repository yet; or "None">
- **Affected artifacts:** <client artifacts holding the answer or needing the update, and assessment sections>
- **Follow-up:** <outstanding work, for example "awaiting confirmed answer in enterprise-inputs/changes/<CR-id>/", "carried forward to requirements elaboration" or "recommended intake-record update not yet recorded"; or "None">
```

## Rules

- **Fallback terminology.** If entries use this workflow's fallback categories, put this statement immediately after the Summary heading:
  > The terminology below is owned by the intake-review workflow for organizing the review. It is not client-defined policy or classification.
- IDs (C-01, C-02, …) are stable and never reused or renumbered.
- **Blocking values and review status** (see [SKILL.md](SKILL.md#review-status)):
  - **Blocking:** needed to determine the intake-readiness conclusion, or to resolve an intake-level entry condition.
  - **Potentially blocking:** it is unclear whether the item is an entry condition, so it is also needed to determine readiness. While a Blocking or Potentially blocking item is Open, the review is `Awaiting clarification`, or `Blocked` for governing-criteria gaps.
  - **Non-blocking:** belongs to requirements elaboration or another later activity. It may stay Open while the review is `Complete`. Its Follow-up names the activity it is carried forward to.
- A response counts only if it is held in the repository's client inputs. A response that exists only in conversation is not recorded; the item stays **Open**.
- **Answered** means a response from a respondent with authority has been recorded. If authority is missing, or the source is unattributed, keep the status **Open** and say in Follow-up what is needed.
- **Superseded:** the question was replaced by a later item. Name that item. **Withdrawn:** the question no longer applies. Give the reason. Keep both entries; never delete one.
- If a later response changes an earlier one, keep the earlier response and mark it superseded, with its date.
- When a response establishes a client fact, the Affected artifacts field names the client artifact that holds it. Any further client artifact that should also hold it goes under Recommended upstream update. The skill never makes that change; it is recorded outside the skill, and the item's follow-up closes once the repository shows it.
