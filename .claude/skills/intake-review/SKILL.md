---
name: intake-review
description: Review a client change-intake record held in this repository for readiness to enter requirements elaboration, using the client templates, standards and guidance in enterprise-inputs/, and manage the clarification questions the review raises through to their answers. Run with /intake-review <CR-id>.
argument-hint: "<CR-id>"
disable-model-invocation: true
---

# Intake review

Review one change request's intake against the client's own standards. Maintain the readiness assessment and its clarification log, and carry the review through pauses for client clarification.

This skill holds **no client rules**. Every criterion, field, category, threshold and role comes from the client material in `enterprise-inputs/`, read fresh on each run. Do not rely on memory, on this file, or on assessments of other changes for client content.

## Ground rules

- **Repository inputs only.** Client evidence is read only from this repository: change information from `enterprise-inputs/changes/<CR-id>/`, and governing material from `enterprise-inputs/templates/`, `standards/` and `guidance/`. Do not accept intake or client answers pasted into the conversation as client evidence, read intake from any other path, record conversation content as client input, or retrieve from external systems (for example Jira, Confluence or SharePoint). If client information exists only outside the repository, the user must add it to the change folder first.
- **Evidence only.** Every statement in the outputs rests on cited client evidence, is a labelled unknown, or is a labelled domain observation. Domain knowledge and plausible inference may prompt a question. They never become client fact, a requirement, or a finding of non-compliance.
- **Invent nothing.** Do not create change IDs, people, names, role assignments, dates, classifications, criteria or answers.
- **`enterprise-inputs/` is read-only.** This skill never creates, updates, supersedes or deletes anything under `enterprise-inputs/`, whatever the evidence or authorization. When a client artifact should change, recommend the update and record it, with its follow-up, in the clarification log. Recording client information is done by the main agent, outside this skill, when the user authorizes it.
- **Owned files.** This skill writes only `delivery/<CR-id>/intake-readiness-assessment.md` and `delivery/<CR-id>/intake-review-clarifications.md`.
- **Supersede, don't erase.** When information in the owned files changes, keep useful history and mark it superseded so it cannot be read as current.
- **Stay in scope.** Do not begin requirements elaboration or any other delivery activity. You may recommend a next activity.
- **Follow the repository conventions** in `CLAUDE.md`, especially where information lives and who has authority over it.

## Runtime input

`$ARGUMENTS` is a change ID whose folder `enterprise-inputs/changes/<CR-id>/` exists.

## Stop conditions

### Before a review can begin: stop and create nothing

Stop without creating or changing any artifact, and tell the user exactly what repository input is missing, when:

1. No change ID was given. List the folders under `enterprise-inputs/changes/` and ask which one to review.
2. `enterprise-inputs/changes/<CR-id>/` does not exist.
3. The change folder contains no intake record for the change.
4. **Review artifacts created outside this skill's contract exist.** A file in `delivery/<CR-id>/` named `intake-readiness-assessment.md` or `intake-review-clarifications.md` does not follow the structure in [assessment-format.md](assessment-format.md) or [clarifications-format.md](clarifications-format.md); a missing companion file counts as non-conforming too. Leave them unchanged. Tell the user they were created outside the current skill contract and that migration is not part of this skill. Ask them to choose a change request without such artifacts, or to handle the existing artifacts outside this skill. Do not convert their IDs, build a clarification log from them, or rewrite their history.

### After a valid target is identified: persist the block, then pause

Once a valid change folder and intake record exist, a problem with the governing information is persisted, not just reported. This applies when:

- no applicable client readiness standard or entry criteria can be found for this change and activity;
- the change's classification is missing, or does not map to the available governing material, and applicability depends on it;
- applicable client standards or guidance conflict, or are too ambiguous to apply.

In these cases:

1. Create or update the clarification log with an **Enterprise guidance gap/conflict** item for each problem. Each item states the governing information needed and which client authority should supply it.
2. Create or update the assessment with **Review status:** `Blocked: governing criteria unavailable or unresolved`. Record the sources checked, what was found and not found, the governing information needed, and the blocking clarification IDs.
3. **Do not present a readiness conclusion or criterion results.** Do not derive criteria from templates, from other changes' standards, or from general practice.
4. Pause (see [Pause](#pause)).

Other evidence problems, such as unmatched or unattributed new evidence on resume, are also persisted as open clarifications rather than resolved by assumption.

## Terminology

Use the observation categories and result terms defined by the applicable client guidance. Client-defined terminology always takes precedence.

Only if the client defines none, use this skill's fallback set:

| Prefix | Category | Meaning |
|---|---|---|
| SF | Standards-based finding | The evidence does not meet an applicable client template, standard, rule or criterion |
| AI | Artifact inconsistency | Two pieces of established client information conflict |
| UR | Known unresolved item | Something the client has explicitly recorded as unknown |
| DO | Domain observation | Worth asking about from domain knowledge, but **not established client fact** |
| EG | Enterprise guidance gap/conflict | Client governing information is missing, ambiguous or contradictory for this review |

Fallback result terms: **Met**, **Met, with note**, **Needs confirmation**, **Not met**.

The client may define categories but not result terms, or the reverse. Use the fallback only for the part the client leaves undefined. Wherever fallback terminology appears in an artifact, put this statement immediately before it:

> The terminology below is owned by the intake-review workflow for organizing the review. It is not client-defined policy or classification.

Enterprise guidance gaps/conflicts and client-position discrepancies are review-process items, always owned by this workflow. Label them as such even when the client defines its own categories.

## Review status

The assessment's **Review status** depends on whether anything still open is needed to determine intake readiness. It does not depend on whether anything at all is still open.

| Status | Use when |
|---|---|
| `Complete` | The readiness determination is supported by the evidence, and no unresolved intake-level blocker or clarification is needed to determine readiness. |
| `Awaiting clarification` | An open clarification is needed to determine the intake-readiness conclusion, or to resolve an intake-level entry condition. List those clarification IDs. |
| `Blocked: governing criteria unavailable or unresolved` | Readiness cannot be assessed because governing criteria are missing, unmappable or conflicting (see the [persisted block](#after-a-valid-target-is-identified-persist-the-block-then-pause)). List the EG clarification IDs. |

The status follows from the **Blocking** value of the open clarifications:

- **Blocking** and **Potentially blocking** items are needed to determine readiness. While any is Open, the status is `Awaiting clarification`, unless the review is `Blocked`. This covers:
  - an unmet or unconfirmed entry condition;
  - an item whose blocking effect is unclear;
  - a client-position discrepancy.
- **Non-blocking** items are questions or open items that belong to requirements elaboration or another later delivery activity. They do **not** keep the review in `Awaiting clarification`. Record them as open in the clarification log and carry them forward under the applicable client guidance on open items. A review with only non-blocking items open is `Complete`.

## Workflow

### 1. Check the prerequisites and the mode

- Apply the [pre-review stop conditions](#before-a-review-can-begin-stop-and-create-nothing).
- **New review:** neither artifact exists in `delivery/<CR-id>/`.
- **Resume:** both artifacts exist and conform, and clarifications are open, whether blocking or non-blocking. Go to [Resume](#resume-after-client-clarification).
- **Reassessment:** both artifacts exist and conform, and the user asks for a fresh review or the client material has changed. Run steps 2–8 and update the artifacts in place, keeping their history.

### 2. Identify the target and its classification

Read the intake record and the classification from the change folder. A missing or unclear classification is a finding. It is also a governing blocker if applicability depends on it.

### 3. Locate the applicable governing material

- List every file in `enterprise-inputs/templates/`, `standards/` and `guidance/`. Do not assume file names.
- Read each one enough to know its purpose and any applicability statement. Select the material that governs:
  - the change or intake record;
  - readiness or entry into requirements elaboration;
  - classification;
  - how intake reviews are conducted (observation categories, result terms, the blocking versus later distinction, use of domain knowledge, audience);
  - general delivery principles.
- Check each document's applicability against the change's classification and against intake review as the activity. Do not apply a document whose applicability is not established for this change. List it as not applied, with the reason.
- If readiness criteria are unavailable, unmappable or conflicting, follow the [persisted block](#after-a-valid-target-is-identified-persist-the-block-then-pause) and stop the workflow there. Lesser gaps that do not prevent assessment become EG items, and the review continues.

### 4. Review the client evidence

- Read every file in `enterprise-inputs/changes/<CR-id>/`.
- Tell the original intake apart from later client confirmations and clarifications. Respect superseded markers: current positions govern, and superseded ones are history.
- Delivery outputs, including the clarification log, are not client evidence.

### 5. Evaluate readiness

- Assess each criterion in the applicable readiness material, using its own numbering and wording. Give a result, quote evidence with a source reference, and link any clarification IDs.
- If the standard defines an overall readiness test, answer each part of it explicitly.
- **Blocking** means an applicable client standard, guidance or decision makes the item an entry condition. If it is unclear whether something blocks, mark it *potentially blocking* and raise a clarification. Everything else may be resolved progressively in later activities, as the client guidance on open items describes.
- Write the conclusion as a single statement, with any conditions named. If the status is `Awaiting clarification`, the statement names the blocking clarification IDs it depends on, and it is not presented as settled.
- **Client position versus review evidence.** If the client evidence states its own readiness position, record it and still assess the criteria independently.
  - If the two agree, say so.
  - If they disagree, report both positions side by side and raise a blocking clarification, directed to the client authority over readiness, asking for the discrepancy to be reconciled.
  - Do not silently override the client's position, and do not silently adopt it against contrary evidence.

### 6. Classify observations

- Classify observations using the [terminology](#terminology) rules.
- Keep domain observations **proportionate**: few, material, phrased as questions. Do not predict controls, requirements, solutions or classification consequences.
- Tag each observation as blocking or progressively resolvable, and give an owner role where action is needed.

### 7. Raise clarifications

- Raise a clarification only where client authority or evidence is needed and the answer matters: an entry condition, a material finding, a material domain observation, a guidance gap, or a client-position discrepancy. One focused question per item. No speculative questionnaires.
- Tag each item **Blocking**, **Potentially blocking** or **Non-blocking**. The tag sets the review status (see [Review status](#review-status)).
- Direct each item to the role with authority over it, using role definitions from client guidance. Name a person only where client evidence assigns that person to the role for this change. If authority for the question is not defined, say so in the item.
- Do not duplicate an existing item. Reference the open item instead.
- Write the items to the clarification log **before** presenting them.

### 8. Write the artifacts and report

- Write or update both artifacts using [assessment-format.md](assessment-format.md) and [clarifications-format.md](clarifications-format.md).
- Set the review status by the [Review status](#review-status) rule.
  - `Awaiting clarification` or `Blocked`: follow [Pause](#pause).
  - `Complete` with non-blocking clarifications still open: do not pause. Carry the open items forward in the assessment, and report them as carried forward.
- Report to the user:
  - the review status and conclusion (or why there is none);
  - blocking items;
  - open clarification IDs, who each is for, and whether each blocks or is carried forward;
  - recommended upstream client-artifact updates, and whether each has been recorded in the repository;
  - any ambiguities.

## Pause

Pause only when the review status is `Awaiting clarification` or `Blocked`, that is, when an open clarification is needed to determine readiness. Open non-blocking clarifications on their own never cause a pause.

When pausing:

- Set **Review status** in the assessment to `Awaiting clarification` (listing the blocking and potentially blocking IDs), or keep the `Blocked: …` status if governing criteria are the problem.
- The persisted artifacts are the hand-off. A later session resumes from the repository, not from this conversation.
- Tell the user that confirmed client answers, and any recommended upstream updates the client authorizes, must be recorded in `enterprise-inputs/` outside this skill: in `changes/<CR-id>/`, or in the governing folders for enterprise guidance. They can then resume with `/intake-review <CR-id>`. List the clarification IDs and recommended updates waiting on that.
- Stop. Do not answer the questions yourself, assume answers, or begin downstream work.

## Resume after client clarification

1. **Load the state.** Read both artifacts. Re-read the governing material and the change folder, and identify client evidence that is new or changed since the last update.
2. **Match the evidence.** Match each piece of new evidence to a clarification ID. If the match is unclear, or the evidence does not show who provided it and in what capacity, leave the item **Open**. Record the reason in Follow-up and ask the user.
3. **Check authority.** Check that the respondent has authority for the answer, using client role guidance. If they don't, record the response, keep the item open, and note who must confirm it.
4. **Record the answer.** Record the response faithfully, citing the repository file that holds it. Then set the status, decision or action, affected artifacts and follow-up.
5. **Check where the facts are held.** The log is workflow evidence, never the only home of a client fact; the cited repository file is. If the fact should also appear in another client artifact (for example, an intake record field), check whether it now does.
   - If it does, close that recommended update in the log, citing the file.
   - If it does not, record or keep the recommended update in the log, with the follow-up open. Do not make the change yourself.
6. **Reassess.**
   - If governing information arrived for a `Blocked` review, run the full assessment now (steps 3–7).
   - Otherwise, reassess only the criteria and observations the new evidence affects, and update the conclusion if it changes.
   - Move superseded statuses, conclusions and results into the assessment's history.
7. **Close or replace items.** Mark items that no longer apply as *Superseded* or *Withdrawn*, with the reason. New questions that arise from the answers get new IDs.
8. **Set the status and report.** Set the review status by the [Review status](#review-status) rule, and report as in step 8. Pause again only if the status is `Awaiting clarification` or `Blocked`. Non-blocking items that remain open are carried forward.
