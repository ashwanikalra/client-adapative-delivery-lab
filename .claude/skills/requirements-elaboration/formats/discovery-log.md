# Contract: `delivery/<CR-id>/requirements/requirements-discovery-log.md`

The durable discovery lifecycle for one change. Each question and its answer stay together. The log is **workflow evidence**: it records what was asked, where the answer is held in the repository, and what followed. It is never the sole authoritative source of a client fact; client answers live in `enterprise-inputs/`, and the log cites them.

Links are relative from `delivery/<CR-id>/requirements/`, for example `../../../enterprise-inputs/...`.

A file conforms only if it has the header, the summary table and entries with the fields below.

## Structure

```markdown
# Requirements Discovery Log: <CR-id>

**Last updated:** <YYYY-MM-DD>

## Summary
| ID | Round | Question (short) | Category | Blocking | Status | Intended respondent | Upstream update recorded? |

## RD-01: <short title>

- **Question:** <single, focused question>
- **Why raised:** <the gap, open item or need, and what depends on it>
- **Category:** <client-defined category if any; otherwise a fallback category>
- **Evidence / source:** <relative links; for a domain-prompted question, "Domain observation — not established client fact">
- **Governing information needed:** <gap/conflict items only: what is missing or conflicting, and the sources checked>
- **Intended respondent / decision authority:** <role under client guidance; a person only if client evidence assigns them; or "role not yet assigned" / "authority not defined in client guidance">
- **Blocking:** Blocking | Potentially blocking (<why unclear>) | Non-blocking (carried to <activity>)
- **Round:** <n>
- **Status:** Open | Answered | Superseded (by RD-nn) | Withdrawn (<reason>)
- **Raised:** <YYYY-MM-DD>
- **Client response:** <faithful record from the repository file; "None yet" while open>
- **Response source:** <relative link, respondent, role as recorded there, date>
- **Authority check:** <whether the respondent has authority for this answer, and the basis in client guidance and participant evidence>
- **Resulting business decision:** <what the response establishes; "None" if input only>
- **Affected artifacts:** <feature sections, story IDs, acceptance criteria, readiness criteria>
- **Recommended upstream update:** <client artifact, correction, role to authorize; or "None">
- **Upstream update recorded:** Yes (<link>) | No | Not applicable
- **Follow-up / next question:** <outstanding work, or the RD ID it led to; or "None">
```

## Fallback categories

Use client-defined categories where they exist. Otherwise use these, preceded immediately after the Summary heading by:

> The categories below are owned by the requirements-elaboration workflow for organizing discovery. They are not client-defined policy or classification.

Discovery question · Domain observation · Business acceptance · Upstream correction · Enterprise guidance gap/conflict · Evidence discrepancy

## Rules

- IDs (`RD-01`, …) are stable, never renumbered or reused. A round is one batch persisted together before being presented.
- A response counts only if held in the repository's client inputs. A response only in conversation is not recorded; the item stays Open.
- **Answered** requires a recorded response from a respondent with authority for it. Missing authority or an unattributed source keeps the item Open, with Follow-up naming who must confirm.
- A later response that changes an earlier one keeps the earlier response, marked superseded and dated.
- Never delete an entry.
- Independent review findings are tracked in the review-findings tracker, not here. An item is raised from a finding only with the user's explicit approval. Its *Why raised* cites the finding ID. Text corrected for a finding is kept, marked superseded and dated, with the finding ID as the cause.
