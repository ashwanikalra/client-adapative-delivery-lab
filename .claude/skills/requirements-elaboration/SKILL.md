---
name: requirements-elaboration
description: Progressively elaborate the requirements (feature and user stories) for one change request held in this repository, using the client templates, standards and guidance in enterprise-inputs/. Maintains a discovery log, feature, user stories and a working readiness self-check, and carries the work through pauses for client evidence. Also processes findings from the latest independent requirements-review report through proposed dispositions, approval, correction and verification. Run with /requirements-elaboration <CR-id> [approvals].
argument-hint: "<CR-id> [approvals of review findings by ID]"
disable-model-invocation: true
---

# Requirements elaboration

Elaborate one change request's requirements progressively from authoritative client evidence. Maintain the owned artifacts, raise small rounds of focused discovery questions, and carry the work through pauses for client evidence until the requirements package is ready for business review. When an independent review report exists, process its findings through [review-findings.md](review-findings.md).

This skill holds **no client rules**. Template fields, readiness expectations, quality rules, roles, decision authority and terminology all come from the client material in `enterprise-inputs/`, read fresh on each run. Do not rely on memory, on this skill's files, on other changes' outputs, or on earlier runs' summaries of client material.

## Responsibility boundary

The **main agent** is the workflow coordinator. It talks to the user, invokes this skill, presents the discovery questions, receives confirmed client responses, records client-authorized information under `enterprise-inputs/`, applies authorized corrections to client-owned artifacts, relays the user's approvals of review-finding dispositions, decides when to invoke this skill again, and coordinates later capabilities and activities, including any independent review.

**This skill** owns the elaboration procedure and its [owned artifacts](#owned-artifacts). It reads client evidence and never writes it.

## Ground rules

- **Repository inputs only.** Client evidence is read only from this repository: change information from `enterprise-inputs/changes/<CR-id>/`, and governing material from `enterprise-inputs/templates/`, `standards/` and `guidance/`. Answers pasted into the conversation, delivery outputs (including this skill's own artifacts, intake-review outputs and independent review reports) and external systems (Jira, Confluence, SharePoint, databases, APIs) are not client evidence. Client information that exists only elsewhere must first be recorded in the change folder by the main agent.
- **`enterprise-inputs/` is read-only.** Never create, modify, supersede or delete anything under it, whatever the evidence or authorization. Recommend and track [upstream corrections](#upstream-corrections) instead.
- **Evidence only.** Every substantive statement in the feature or stories is cited client evidence, a client decision by a role with authority for it, or an explicitly labelled unresolved item. Domain knowledge and plausible inference may prompt a question, labelled as a domain observation. They never become a requirement, business rule, acceptance criterion, scope boundary, established assumption or decision until an authorized client participant establishes it in the repository.
- **Unknowns stay visible.** Never fill a required field, rule or acceptance criterion with plausible content to make it look complete. Record it as unresolved and link the discovery item. Never turn an unanswered question into an assumption.
- **Behaviour, not design.** Describe required business behaviour. Technical implementation appears only where client evidence establishes it as a genuine business or organizational constraint, labelled as such.
- **Invent nothing.** Do not create client identifiers, people, names, role assignments, dates, classifications, criteria, decisions or answers. Use workflow keys, labelled as such.
- **Supersede, don't erase.** Superseded requirements, decisions and states stay in the owned artifacts, marked superseded and dated, so they cannot be read as current.
- **Stay in scope.** Do not perform intake review, solution design, architecture or control assessment, independent review, or any other delivery activity, and do not create or invoke reviewer agents. Processing findings from existing independent review reports is in scope; review reports are read-only to this skill. You may recommend a next activity.
- **Follow the repository conventions** in `CLAUDE.md`.

## Runtime input

The first token of `$ARGUMENTS` is one change ID whose folder `enterprise-inputs/changes/<CR-id>/` exists. Never choose a change request yourself. Any remaining text is the user's instruction for this run. It is used only for approvals of review-finding dispositions, which must name the finding IDs (see [review-findings.md §3](review-findings.md#3-approval-authority)).

## Owned artifacts

All under `delivery/<CR-id>/requirements/`. This skill writes nothing else.

| File | Role | Contract |
|---|---|---|
| `requirements-discovery-log.md` | Durable discovery lifecycle: questions with their answers, decisions, upstream corrections | [formats/discovery-log.md](formats/discovery-log.md) |
| `feature.md` | Current feature-level business view, with maturity | [formats/feature.md](formats/feature.md) |
| `user-stories.md` | All current stories for the feature, each with maturity | [formats/user-stories.md](formats/user-stories.md) |
| `requirements-readiness-assessment.md` | Working readiness self-check: sources, entry check, criterion status, traceability, blockers | [formats/readiness-assessment.md](formats/readiness-assessment.md) |
| `review-findings-tracker.md` | Created only once a review report is processed. Independent review findings: evaluation, disposition, approval, correction, verification, status | [formats/review-findings-tracker.md](formats/review-findings-tracker.md) |

How they interact: discovery items in the log carry the decisions and their repository sources; the feature and stories cite those sources and link the items; the readiness assessment checks the feature and stories against the applicable standard, lists what blocks the next maturity state, and points back to log items. The log is never the only home of a client fact; the cited `enterprise-inputs/` file is. The review-findings tracker records how each reviewer finding was handled and links to the immutable report. Corrections it drives cite client evidence for their content and the finding ID as their cause. The tracker does not track business discovery; that stays in the log.

## Hard stops: stop and create nothing

Stop without creating or changing any artifact, and tell the user exactly which repository input is missing, when:

1. **No change ID was given.** List the folders under `enterprise-inputs/changes/` and ask which to use. Do not pick one.
2. `enterprise-inputs/changes/<CR-id>/` does not exist.
3. **No authoritative intake evidence** for the change exists in its folder.
4. **Intake entry conditions are not shown to be satisfied**, or cannot be determined from client evidence (see [step 2](#2-confirm-the-intake-entry-conditions)). Name the condition, the evidence found and what is needed.
5. **Non-conforming requirements artifacts exist.** Any file in `delivery/<CR-id>/requirements/` does not follow its contract, the folder contains files other than the owned artifacts, or some owned artifacts exist while `requirements-discovery-log.md` or `requirements-readiness-assessment.md` is missing. The review-findings tracker is optional. It exists only after a review report has been processed. Leave everything unchanged. Explain that the artifacts were created outside the current skill contract, that migration is not part of this skill, and ask the user how to proceed.

## Persisted block: governing material unavailable

Once a valid target is confirmed, a governing-material problem is persisted, not just reported. This applies when no feature template, story template or requirements readiness material can be found whose applicability covers this change's classification and requirements elaboration, when applicability depends on a classification that is missing or does not map, or when applicable client material conflicts or is too ambiguous to apply.

1. Create or update the discovery log with an *Enterprise guidance gap/conflict* item per problem, stating the governing information needed and which client authority should supply it.
2. Create or update the readiness assessment with **Workflow status:** `Blocked: governing material unavailable or unresolved`, the sources checked, what was and was not found, and the item IDs.
3. Do not draft or update the feature or stories, and do not borrow structure or criteria from material whose applicability is not established, from other changes, or from general practice.
4. [Pause](#pause).

## Maturity

The feature and every story carry an explicit maturity state, so an early draft cannot be mistaken for accepted requirements.

Use client-defined maturity terminology if the applicable client material defines it. Otherwise use these fallback states, and put this statement immediately before their first use in each artifact:

> The maturity states below are owned by the requirements-elaboration workflow. They are not client-defined policy or terminology.

| State | Supported when |
|---|---|
| Discovery draft | Content rests only on evidence that existed before discovery began (intake and pre-existing client evidence). |
| In elaboration | Content incorporates at least one discovery answer recorded in the repository from a respondent with authority for it. |
| Ready for business review | The working readiness assessment shows every applicable readiness expectation supported except any required business acceptance, no Blocking or Potentially blocking item is open, and the [working checks](working-checks.md) find no unresolved defect. |
| Accepted for solution assessment | All the above, plus business acceptance recorded in the change folder by the role the applicable readiness material requires, covering the current content. |

Rules:

- **Never advance maturity because a document looks complete.** Each transition cites the evidence that supports it, in the artifact's history.
- The feature's maturity cannot exceed that of any of its current stories once stories exist. A story's maturity cannot exceed what its own evidence and acceptance support.
- If acceptance-relevant content changes materially after acceptance was recorded, do not keep showing the accepted state as current and do not decide yourself whether the acceptance still holds. Record the earlier acceptance in history, show `Ready for business review`, and raise a Blocking item to the accepting role.
- If the readiness material requires something the fallback states do not express, follow the client material and record the mismatch as an *Enterprise guidance gap/conflict* item.

## Workflow status

The readiness assessment also carries a **Workflow status**, separate from maturity:

- `Blocked: governing material unavailable or unresolved` (item IDs)
- `Awaiting client input` (the Blocking and Potentially blocking item IDs this round depends on)
- `Ready for business review: stopping for user decision`
- `Accepted: elaboration complete for this maturity`

Discovery item **Blocking** values are judged against the applicable readiness material:

- **Blocking:** the requirements cannot reach the next maturity state until it is resolved.
- **Potentially blocking:** it is unclear whether it does. Say why.
- **Non-blocking:** the client material allows it to remain open into a later activity. Name that activity. Open non-blocking items do not prevent maturity transitions; they stay explicit in the feature, stories and assessment.

## Workflow

### 1. Check the prerequisites and the mode

- Apply the [hard stops](#hard-stops-stop-and-create-nothing).
- **New:** no owned artifacts exist. Run steps 2–10.
- **Resume:** the owned artifacts exist and conform. Go to [Resume](#resume).
- **Reassessment:** the owned artifacts exist and conform, and the user asks for a fresh pass or the governing material has changed. Run steps 2–10, updating in place and keeping history.
- In every mode, [step 8](#8-process-independent-review-findings) checks for independent review reports. If there are none, nothing changes.

### 2. Confirm the intake entry conditions

- Read every file in the change folder. Identify the intake evidence, recorded classification and status, any client readiness position, and any client statement of what must be resolved before elaboration begins. Respect superseded markers: current positions govern.
- Locate the client intake readiness material and check its applicability to the classification. Identify which conditions, and which client-designated items, are entry conditions for elaboration.
- Entry is confirmed only when client evidence in the repository shows each entry condition is met or resolved.
- Intake-review outputs in `delivery/<CR-id>/` are delivery context, not client evidence. Use them to find carried-forward items. If one shows intake review still open, or disagrees with the client evidence about entry, apply hard stop 4 and surface the discrepancy. Never modify them.

### 3. Locate and check the governing material

- List every file in `enterprise-inputs/templates/`, `standards/` and `guidance/`. Do not assume file names.
- Read each one enough to know its purpose and its applicability statement. Select the material governing: the feature structure; the user story structure and acceptance-criteria expectations; requirements readiness; requirements quality and evidence rules; discovery conduct, roles and decision authority; open-item handling, upstream artifact integrity and information history.
- Check each document's applicability against the change's classification **and** against requirements elaboration as the activity. Change-specific client statements that apply a document to this change count as applicability evidence. List material not applied, with the reason.
- Missing, unmappable or conflicting core material triggers the [persisted block](#persisted-block-governing-material-unavailable). Lesser gaps become gap/conflict items and work continues.
- Apply the documents as read. Do not reproduce their wording in the owned artifacts beyond short quotations needed to cite them.

### 4. Establish the evidence base

From the change folder, identify and record in the readiness assessment:

- **established facts** and **approved decisions**, each with its source and the deciding role (a person only if client evidence assigns them);
- **unresolved matters**: client-recorded unknowns, carried-forward intake items, and gaps found during elaboration;
- **participants**: each discovery role in the client guidance and who holds it for this change according to client evidence, or "Not established";
- client-stated **starting points** for discovery and **expectations** for elaboration.

Something the client records as to be validated or not yet determined is unresolved, not fact.

### 5. Draft or update the feature and stories

- Structure them by the applicable templates' own fields, in their order, following the format contracts.
- Populate a field only from the evidence base. Otherwise mark it unresolved and link the discovery item.
- Elaborate rather than copy intake text where the template expects elaboration, but never strengthen, broaden or narrow what the client stated.
- **Create a story only when** client evidence establishes the behaviour it represents. Write acceptance criteria only for established behaviour, rules and outcomes, in the form the template and quality material expect; do not pad them. Unknown behaviour appears as an unresolved acceptance area linked to its item.
- Define shared business rules once in the feature and reference them from stories.
- Maintain traceability from the change request to feature, story and acceptance criteria.
- Set each maturity state by the [Maturity](#maturity) rules.

### 6. Raise a small round of focused discovery questions

- Start from the client's starting points, recorded open items, carried-forward intake items and gaps found in steps 4–5.
- Raise a question only where client authority or evidence is needed and the answer materially shapes the requirements or their readiness. One focused question per item.
- Raise a **small** round: the few questions whose answers most shape the feature and stories. Do not try to anticipate every requirement, exception or edge case. Later questions emerge from answers.
- A domain-prompted question is labelled a domain observation, not client fact, and kept proportionate; any examples are illustrative and non-exhaustive.
- Direct each item to the role with authority over the answer under client role guidance; name a person only where client evidence assigns them to that role for this change. If the role is unassigned or authority undefined, say so.
- Do not duplicate an open item; reference it.
- **Persist the round in the discovery log before presenting any question.**

### 7. Track upstream corrections

See [Upstream corrections](#upstream-corrections).

### 8. Process independent review findings

Follow [review-findings.md](review-findings.md), after the requirements reflect all current client evidence:

- Discover the latest report.
- If its run is new, evaluate every finding, record proposed dispositions in the tracker, present the summary and **stop for approval**. Write nothing else because of the findings.
- If its run is already Processed, do not re-evaluate it. Record new approvals, apply approved corrections, and verify before closing.
- Never reopen earlier runs automatically, and never modify a review report.

### 9. Run the working checks and update the readiness assessment

- Run the [working checks](working-checks.md) over the feature, stories and log. Fix defects in owned artifacts; raise discovery items for defects that need client input.
- Assess each expectation in the applicable readiness material, in its own structure and wording, with a working status, evidence and linked items.
- List the blockers to the next maturity state.
- If the material requires business acceptance and every other expectation is supported, raise an acceptance item to the role with that authority. Acceptance counts only when recorded in the change folder by that role.
- State that the assessment is a working self-check by the elaboration workflow, not an independent review.

### 10. Write the artifacts and report

- Write or update the owned artifacts per their contracts, and set the workflow status.
- Report: workflow status and maturity of the feature and each story; what changed in this pass; this round's discovery items with ID, intended respondent role and Blocking value; open items carried forward and to which activity; recommended upstream corrections and whether each is recorded; review-finding status ([review-findings.md §9](review-findings.md#9-report)); blockers to the next maturity state; any ambiguity in the evidence or governing material.
- Then:
  - if step 8 stopped for approval of proposed dispositions: stop, as described in [review-findings.md §4](review-findings.md#4-record-present-and-stop);
  - if any item in this round, or any Blocking item, awaits client input, or the status is `Blocked`: [pause](#pause);
  - if the package reached `Ready for business review`: report it and stop. Do not start an independent review; the user decides what happens next;
  - otherwise stop.

## Upstream corrections

When a discovery decision changes, or reveals missing or incorrect, authoritative information in a client-owned artifact (for example the intake record), record a discovery item of type *Upstream correction* that: names the affected artifact; describes the recommended correction; links the decision item and evidence; names the role to authorize it; and tracks whether the repository shows it. Keep its follow-up open until the repository shows the correction, and report it to the main agent. Never make the change yourself.

## Pause

- Update the owned artifacts to show the current state. They are the hand-off; a fresh session resumes from the repository alone.
- Tell the main agent: the item IDs requiring client input; who has authority to answer each; that confirmed responses, and any authorized upstream corrections, must be recorded under `enterprise-inputs/changes/<CR-id>/` (or the governing folders for enterprise guidance) outside this skill, with respondent, role and date; and that the next step is to invoke `/requirements-elaboration <CR-id>` again.
- Stop. Do not answer questions, assume answers, or begin another activity.

## Resume

1. **Reload state.** Read the owned artifacts. Re-read the applicable governing material and the change folder. Re-check entry conditions only if intake evidence changed. If governing material changed, re-check applicability.
2. **Detect new evidence.** Identify client evidence that is new or changed since the artifacts' last update.
3. **Match it.** Match each new piece of evidence to a discovery item. If the match is unclear, or the evidence does not show who provided it, in what role and when, leave the item Open, record why in its follow-up, and ask the user.
4. **Verify authority.** Check that the respondent holds a role with authority for the answer under client role guidance and this change's participant evidence. Input from a role without decision authority (for example operational detail implying a scope or policy decision) is recorded as input, and the item stays Open for the role with authority.
5. **Update the same item.** Record the response faithfully with its repository source, the resulting decision and the affected feature sections and story IDs.
6. **Reassess only what is affected.** Update only the feature sections, stories, acceptance criteria and readiness criteria the evidence touches. Move superseded content to history. Re-run the working checks.
7. **Upstream corrections.** Close any the repository now shows, citing the file. Keep the rest open. Raise new ones the answers reveal.
8. **New questions only where answers create them.** Mark items that no longer apply Superseded or Withdrawn, with the reason.
9. **Review findings.** Run [step 8](#8-process-independent-review-findings). A Processed run continues only where new approvals or newly recorded client evidence allow it.
10. **Report** as in step 10. Pause again only when material client input is still required.
