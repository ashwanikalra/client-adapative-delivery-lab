# Processing independent review findings

How this skill handles the findings in independent requirements-review reports. A reviewer writes these reports to `delivery/<CR-id>/requirements-reviews/`, outside this skill. The skill evaluates each finding, records proposed dispositions in the [review-findings tracker](formats/review-findings-tracker.md), stops for approval, applies only approved corrections, and closes a finding only after verifying it.

Boundaries:

- **Reports are read-only and are not client evidence.** Never create, modify or delete anything under `requirements-reviews/`. A finding is a claim to check against client evidence. It is not a fact, a decision or a requirement.
- **Do not review, re-review or invoke a reviewer.** Evaluating findings is not an independent review. Never request or start another review run.
- **No reviewer recommendation becomes a business requirement** unless the client authority for it establishes that requirement in `enterprise-inputs/`.
- All the ground rules in [SKILL.md](SKILL.md) still apply. That includes read-only `enterprise-inputs/`, evidence only, inventing nothing, and superseding instead of erasing.

## 1. Discover the latest report

1. List `delivery/<CR-id>/requirements-reviews/`. Consider only files named `independent-review-NNN.md`, where `NNN` is three digits. Report any other file there as unexpected and ignore it.
2. If no report exists, skip the rest of this procedure. The normal workflow continues unchanged.
3. The **latest report** is the one with the highest `NNN`. Its run ID is the one the report states. If that run ID does not match `IR-NNN` from the file name, or the report has no identifiable findings, do not process it. Surface the discrepancy.
4. Decide what to do from the tracker:

| Tracker state for the latest run | Action |
|---|---|
| No tracker, or the run is not in it | **Proposal pass** (sections 2–4) for this run only |
| Run present, `In progress` | Finish the proposal pass for the findings that have no disposition yet |
| Run present, `Processed` | Do not re-evaluate it. Continue the open work in sections 5–7 only where something new allows it |

5. Earlier runs are never processed or reopened automatically. If an earlier report has no run entry, report that to the user and leave it alone unless the user asks for it to be processed. Open findings from earlier runs stay as recorded. Continue their approved work under sections 5–7 like any other open finding.
6. For every run in the tracker, check that each tracked finding ID still appears in its report. If one does not, do not act on that run. Surface the discrepancy, because reports are meant to be immutable.

If owned artifacts do not exist yet (New mode) but a report does, do not process it. Report the inconsistency.

## 2. Evaluate every finding (proposal pass)

Track every item the report presents as a finding or observation. Under the reviewer's fallback scheme, these are its F, C, G, D and L items. Do not track questions or other items that only restate or point to tracked findings or existing discovery items. List them under *Report items not tracked as findings*, with the reason.

For each finding, independently:

1. Read the finding in the report, then go to the location it names in the current requirements artifacts. The report reviewed an earlier state, so the issue may already be fixed or may have changed.
2. Check the finding against the authoritative client evidence and the applicable templates, standards and guidance, read fresh as in [SKILL.md step 3](SKILL.md#3-locate-and-check-the-governing-material). Follow the report's citations and confirm what they actually say.
3. Decide whether the finding is supported, partly supported or unsupported. Judge its **readiness impact** against the applicable readiness material. The reviewer's severity is an input, not the answer.
4. Propose **one** disposition and its approval authority (section 3). Record the evidence and reasoning.

Dispositions:

| Disposition | Use when | Status after approval |
|---|---|---|
| **Correct using existing authoritative evidence** | The finding is valid, and the correction only aligns the artifacts with what client evidence and applicable material already establish: fidelity to the source, labelling, traceability, history, required fields or stale text. | Approved for correction, then Closed after verification |
| **Client clarification or decision required** | The finding is valid or may be valid, but resolving it would add, change, strengthen, narrow or reinterpret business behaviour, rules or scope, or needs a process, standards or governance interpretation that the evidence does not settle. | Awaiting client decision |
| **Domain observation for future consideration** | The finding comes from domain knowledge, not client evidence. | Deferred (future consideration) |
| **Disputed or unsupported finding** | The evidence contradicts the finding, or the finding misreads its source. Cite what the evidence actually says. | Rejected with justification |
| **Legitimately deferred** | The client material or a client decision allows the item to stay open into a later activity, and it is explicit and owned where required. Cite that allowance. | Deferred |
| **No action required** | The finding is already addressed in the current artifacts, or it needs no change. Give the justification. | Closed |

Never propose a correction whose content is not already established in client evidence. When it is unclear whether a correction is purely documentary or changes business meaning, treat it as **Client clarification or decision required**.

Finding statuses:

- **Proposed:** a disposition is recorded and presented, but no approval decision is recorded.
- **Awaiting approval:** the correction is specific, and it is waiting for approval from a client authority (section 3) that is not yet recorded.
- **Awaiting client decision:** the content itself needs a client decision or clarification.
- **Approved for correction:** the required approval is recorded. The correction is not yet applied, or it failed verification.
- **Closed:** verified as described in section 7, or the no-action disposition was confirmed.
- **Deferred:** a legitimately deferred finding, or a domain observation kept for future consideration.
- **Rejected with justification:** the disputed disposition was confirmed.

## 3. Approval authority

Use these workflow responsibility boundaries. Resolve each role to its definition in the client's role guidance and to its holder for this change from the change folder, both read at runtime. Name a person only when client evidence assigns them to that role for this change. Otherwise write "holder not established". If client guidance assigns the authority differently, client guidance governs. Record the mismatch as an *Enterprise guidance gap/conflict* item.

| Matter | Approval authority |
|---|---|
| Technical or documentation corrections already supported by authoritative client evidence; confirming no-action, disputed, deferred and domain-observation dispositions where existing evidence supports them | **The user**, acting as solution/workflow designer |
| New or changed business requirements, business rules, acceptance behaviour or scope | **The accountable business/product owner** |
| Interpretation of the client's process, standards or governance | **The Client Delivery Lead** |

Client-authority approvals and decisions count only when recorded under `enterprise-inputs/` with role and date. The main agent records them, not this skill. A user approval counts only when the user explicitly names the run or the finding IDs, either in this skill's arguments or in a message in the current session after the summary was presented. It is recorded in the tracker as a workflow authorization. It is not client evidence and never stands in for client authority. Silence, "continue", or a reviewer recommendation is never approval. Never invent an approval.

## 4. Record, present and stop

1. Write every evaluated finding to the tracker with status **Proposed** and Approval status **Pending**, or **Not required** where none applies. When every finding has a disposition, set the run to **Processed** and record the date.
2. In this pass, write **only** the tracker. Do not change the feature, stories, acceptance criteria, business rules, discovery log or readiness assessment because of review findings. Work the normal workflow does in the same invocation because of new client evidence is unaffected.
3. Present a concise summary: run ID and report link; one line per finding with ID, proposed disposition, readiness impact and approval authority; findings awaiting client authority, with the question and the role for each; findings the user may approve now.
4. Tell the main agent that:
   - user approvals must name the finding IDs;
   - client decisions and approvals must be recorded under `enterprise-inputs/changes/<CR-id>/`, with respondent, role and date, before the skill continues;
   - the next step is to invoke `/requirements-elaboration <CR-id>` again with the approvals.

   Then stop.

## 5. Record approvals and client decisions

On a later invocation for a processed run:

- **User approval given:** record it against each named finding. A finding the user approved whose authority is the user moves to the post-approval status in the disposition table. If the user rejects or changes a disposition, record that in History and follow the user's direction within these rules.
- **Client authority recorded in the repository:** match it to the finding and verify the respondent's authority, as in [Resume](SKILL.md#resume) steps 3–4. A client decision that settles an *Awaiting client decision* finding does not apply itself. Re-evaluate the finding, propose a correction based on the now-recorded evidence, and get user approval to apply it.
- **Client authority required but not recorded:** keep the finding *Awaiting client decision* or *Awaiting approval*. Do not ask again within this cycle unless the user directs it.
- **Discovery items:** raise a discovery-log item for a finding only when the user explicitly approves raising it. This applies especially to domain observations. The new item cites the finding ID in *Why raised*, and the tracker links the item. If an existing discovery item already covers the matter, link it and do not raise a duplicate.

## 6. Apply approved corrections

For each finding that is **Approved for correction**:

- Change only the owned artifacts the correction affects: feature, stories, acceptance criteria, business rules, discovery log. Use only existing authoritative evidence. Keep provenance labels pointing at client evidence or decisions, never at the review report.
- Preserve traceability and history. Superseded content stays, marked superseded and dated, and its cause cites the finding ID, for example `IR-001-F01`.
- Introduce no business behaviour the evidence does not establish. Never modify `enterprise-inputs/`. If a correction needs a client artifact changed, raise an [upstream correction](SKILL.md#upstream-corrections) item.
- Apply the [Maturity](SKILL.md#maturity) rules to the changed content. That includes the rule for material change after acceptance.
- Record what was changed under *Correction applied*.

## 7. Verify, then close

For each applied correction:

1. Re-read the affected artifact sections after the change.
2. Check that the change addresses the original finding as reported.
3. Check consistency with related requirements, business rules, acceptance criteria and the authoritative client evidence.
4. Record the verification result, date and what was checked.
5. Set **Closed** only if verification passed. If it failed, keep the finding **Approved for correction**, record what remains, and report it.

Then run the [working checks](working-checks.md) and update the readiness assessment, as in the normal workflow. Do not invoke the reviewer again to verify.

## 8. Deferred findings and domain observations

- **Domain observations** are recorded as suggestions for future consideration, not as discovery questions or requirements. Use the Deferral field to record that the observation is for future consideration, the activity if one is evident, and the role that would decide. Do not ask the business about them in this cycle.
- **Legitimately deferred** findings record why they are deferred, the subsequent activity, any known coordinating responsibility, and the follow-up required. Do not re-raise them with the business in this cycle. Where they block the next maturity state, they appear in the readiness assessment, as in [SKILL.md step 9](SKILL.md#9-run-the-working-checks-and-update-the-readiness-assessment).

## 9. Report

Add to the skill's report:

- the run processed or continued, and its run status;
- findings by status;
- approvals recorded in this invocation;
- corrections applied, with their verification results;
- findings still awaiting client authority, with the role for each;
- any unprocessed earlier report or discrepancy.
