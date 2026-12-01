# Working checks

These are working checks performed by the same capability that creates the requirements. They are a self-check, **not an independent review**, and must never be presented as one. A separate reviewer may be introduced by the user. This skill does not create or invoke one. It only processes existing review reports (check 13).

Each check is made against the applicable client material as read at runtime. This file names what to check, not the client's rules.

| # | Check | Pass when |
|---|---|---|
| 1 | Required feature fields | Every field the applicable feature template marks required is present, populated from evidence or explicitly unresolved with a linked item. Conditional fields appear only where evidence makes them applicable. |
| 2 | Required story fields | Every field the applicable story template marks required is present for every current story, populated or explicitly unresolved. |
| 3 | Change request → feature traceability | The feature links the originating change request and its context and scope cite it. |
| 4 | Feature → story traceability | Every story links the feature, and every feature-level required behaviour is covered by a story or is explicitly unresolved. |
| 5 | Acceptance criteria present | Every current story has acceptance criteria for its established behaviour, or explicit unresolved acceptance areas, in the form the applicable template and quality material expect. |
| 6 | Open questions and owners | Every unresolved value links a discovery item; every item needing resolution has an intended respondent role, or states that the role is unassigned. |
| 7 | Consistency | Feature scope, exclusions, shared business rules, stories and acceptance criteria do not contradict each other or the current client evidence. |
| 8 | Implementation language | No requirement or criterion prescribes technical implementation unless client evidence establishes it as a constraint and it is labelled so. |
| 9 | Unsupported facts or hidden assumptions | Every substantive statement carries a provenance label; no domain observation, inference or unanswered question appears as fact, requirement or established assumption. |
| 10 | Maturity labels | Each artifact's maturity state is supported by the evidence the maturity rules require, and the terminology statement is present where fallback states are used. |
| 11 | Decisions applied consistently | Every answered item's decision is reflected in all affected sections and stories, and no superseded content appears current. |
| 12 | Outstanding upstream corrections | Every upstream correction item shows whether the repository records it; open ones are listed in the readiness assessment. |
| 13 | Independent review findings | *Not applicable* if no review-findings tracker exists. Otherwise: every finding of a Processed run has a disposition; no finding is Closed without passed verification or confirmed no-action; no Approved-for-correction finding is left unverified; findings judged Blocking or Potentially blocking that are not Closed, Deferred or Rejected appear as blockers in the readiness assessment. Findings awaiting approval are not counted as defects. |

Record the result of each check in the readiness assessment: **Pass**, **Defect fixed** (owned artifact corrected in this pass), or **Open** (with the linked discovery item). These result terms are workflow-owned.
