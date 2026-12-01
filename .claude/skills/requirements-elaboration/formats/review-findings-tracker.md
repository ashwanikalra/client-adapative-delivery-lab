# Contract: `delivery/<CR-id>/requirements/review-findings-tracker.md`

The durable record of how this workflow handled findings from independent requirements-review reports for one change: what each finding said (by reference), how it was evaluated, the proposed disposition, who must approve it, what was corrected, how the correction was verified, and the finding's status. Procedure: [review-findings.md](../review-findings.md).

The tracker is **workflow evidence**, separate from the discovery log. Review reports are advisory delivery outputs, not client evidence; client facts and decisions are still cited from `enterprise-inputs/`. The tracker does not copy review reports: it keeps the original finding IDs, a one- or two-sentence summary and a link.

The file exists only once a review report has been processed. Links are relative from `delivery/<CR-id>/requirements/`, for example `../requirements-reviews/independent-review-001.md` and `../../../enterprise-inputs/...`.

A file conforms only if it has the header, the warning, the terminology statement, the two summary tables and a run section, with the fields below, for every run in the Review runs table, and every run links a report that exists.

## Structure

```markdown
# Review Findings Tracker: <CR-id>

> Maintained by the requirements-elaboration workflow. Review reports are independent, advisory
> delivery outputs, not client evidence. A disposition is a proposal until the approval it needs
> is recorded here; no reviewer recommendation becomes a requirement without client authority.

**Last updated:** <YYYY-MM-DD>

> The dispositions, approval statuses, finding statuses and run statuses below are owned by the
> requirements-elaboration workflow. They are not client-defined policy or terminology.

## Review runs
| Run ID | Report (link) | Review date | Reviewer recommendation (as stated) | Run status | Date processed | Findings not Closed |

## Findings summary
| Finding ID | Run | Reported category / severity | Short title | Proposed disposition | Approval authority | Approval status | Finding status |

## Run IR-NNN

- **Source report:** <relative link> (immutable; not modified by this workflow)
- **Review date and state reviewed:** <as stated in the report>
- **Reviewer recommendation:** <term as stated in the report>
- **Run status:** In progress | Processed
- **Date processed:** <YYYY-MM-DD every finding had a recorded disposition; or "Not yet">
- **Report items not tracked as findings:** <IDs, each with the reason (for example "restates IR-NNN-C01", "refers to existing RD-nn"); or "None">

### IR-NNN-Xnn: <short title>

- **Reported category / severity:** <as stated in the report>
- **Reported location:** <as stated in the report>
- **Finding (summary):** <one or two sentences; see the source report for the full text>
- **Related report items:** <question or other item IDs from the same report; or "None">
- **Evaluation:** <evidence checked, with links to client sources and requirements artifacts; whether the finding is supported, partly supported or unsupported, and why>
- **Readiness impact:** Blocking | Potentially blocking (<why unclear>) | Non-blocking — judged against the applicable readiness material, not copied from the reviewer's severity
- **Proposed disposition:** <one of the six dispositions in review-findings.md>
- **Approval authority:** <role, and holder per client evidence or "holder not established"; "User (solution/workflow designer)"; or "None required (<reason>)">
- **Approval status:** Pending | Approved (<approver and role; where recorded: repository link, or "user instruction in session"; date>) | Not approved (<who, date, outcome>) | Not required
- **Corrective action / follow-up:** <the specific correction, or the decision or evidence still needed and from whom>
- **Linked discovery items:** <RD-nn raised or referenced, with the user approval that created it; or "None">
- **Deferral:** <Deferred only: why deferred; the subsequent activity; known coordinating responsibility; required follow-up. Otherwise omit>
- **Affected artifacts:** <feature sections and keys, story and AC IDs, RD items, readiness criteria>
- **Correction applied:** <date and what changed, where> | Not yet | Not applicable
- **Verification:** <date; Passed or Failed; what was re-read and checked; what remains if Failed> | Not yet | Not applicable
- **Finding status:** Proposed | Awaiting approval | Awaiting client decision | Approved for correction | Closed | Deferred | Rejected with justification
- **Evidence and references:** <relative links>
- **History:** <dated status, disposition and approval changes, each with its cause>
```

## Rules

- Finding IDs are the reviewer's own IDs, preserved exactly. Never renumber, reuse or merge them. A later run's finding gets its own entry even when it repeats an earlier one; cross-reference the earlier ID in its evaluation.
- Never delete a run or finding entry. A changed disposition, approval or status keeps its earlier value in the finding's History, dated, with its cause.
- **Approved** names the approver's role and where the approval is recorded. Client-authority approvals cite a file under `enterprise-inputs/`. User approvals cite "user instruction in session" with the date and the finding IDs it named. Silence, a general instruction to continue, or a reviewer recommendation is never an approval.
- **Closed** requires Verification **Passed**, or, for a no-action disposition, the user's confirmation recorded under Approval status and the justification re-checked.
- Run status is **Processed** only when every tracked finding of that run has a recorded proposed disposition, evaluation and approval authority. It says nothing about whether findings are corrected or closed.
