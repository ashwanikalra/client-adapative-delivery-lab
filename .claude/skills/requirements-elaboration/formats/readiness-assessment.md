# Contract: `delivery/<CR-id>/requirements/requirements-readiness-assessment.md`

A **working** readiness view for one change, maintained by the elaboration workflow. It is not the final independent review. Write it for the audience the client's requirements guidance names; if none is named, say so.

Links are relative from `delivery/<CR-id>/requirements/`.

A file conforms only if it has the header fields and numbered sections below, in this order.

## Structure

```markdown
# Requirements Readiness Assessment (Working): <CR-id>

> This is a working self-check by the requirements-elaboration workflow, made by the same
> capability that drafts the requirements. It is not an independent review and not
> business acceptance.

**Request:** <title as recorded in the intake>
**Classification:** <as recorded>
**Workflow status:** <per SKILL.md>
**Feature maturity:** <state> · **Next maturity state:** <state, or "None">
**Business acceptance:** Not required by applicable material | Not yet provided | Provided (<link, role, date>)
**Last updated:** <YYYY-MM-DD>
**Audience:** <from client guidance, or "Not defined in client guidance">

## Sources
| Ref | Source (relative link) | Type | Applicability to this change and to requirements elaboration |
Then material considered but not applied, with the reason.
Blocked: also what was searched for and not found.

## 1. Entry check
Each intake entry condition, the client evidence showing it met or resolved, and any
intake-review outputs consulted as delivery context (not client evidence).

## 2. Evidence base
### 2.1 Established facts and approved decisions
| ID | Fact or decision | Decided by (role) | Source |
### 2.2 Participants
| Role (client guidance) | Holder for this change | Source |
### 2.3 Client starting points and expectations for elaboration

## 3. Readiness criteria (working status)
Name the applicable Requirements Readiness Standard and link it.
| Criterion (client structure and wording) | Working status | Evidence and notes | Discovery items |
Blocked: omit the table; state why.

## 4. Missing business or scope decisions
Decisions the requirements need from the client, with the RD item and the role with authority.

## 5. Unknowns that may continue into a later activity
Explicit open items the applicable material allows to remain open, each with its owner
where resolution is required, its RD item and the activity it continues into.

## 6. Traceability and consistency
CR → feature, feature → stories, stories → acceptance criteria coverage, and any
contradictions found.

## 7. Working checks
| # | Check | Result (Pass / Defect fixed / Open) | Notes and items |

## 8. Blockers to the next maturity state
Each blocker with its RD item, or independent review finding ID from the review-findings
tracker, and who must act.

## 9. Recommended upstream corrections
| RD item | Client artifact | Recommended correction | Recorded in repository? |

## 10. History
Dated entries for changes to workflow status, maturity, criterion status and acceptance.
Quote each superseded position and mark it superseded, with its cause.
```

## Rules

- **Working status terms.** Use client-defined terms if any. Otherwise use **Supported**, **Partly supported**, **Not yet supported**, **Not applicable (with reason)**, preceded immediately by:
  > The status terms below are owned by the requirements-elaboration workflow for this working self-check. They are not client-defined policy.
- Quote client criterion wording; do not paraphrase it into stronger claims.
- A changed status keeps a note of its earlier value or a pointer to the history entry.
- IDs used here (for facts and decisions, for example EF-n, AD-n) are stable and never reused.
