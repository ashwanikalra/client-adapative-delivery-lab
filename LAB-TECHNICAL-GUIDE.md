# Lab technical guide

How the lab actually works, written as a reference for my future self. For the short tour, see [LAB-OVERVIEW.md](LAB-OVERVIEW.md).

Describes the repository as of 2026-12-08 (commit `2ece096`).

**Contents**

1. [Overall workflow](#1-overall-workflow)
2. [Skill-by-skill reference](#2-skill-by-skill-reference)
3. [Artifacts and identifiers](#3-artifacts-and-identifiers)
4. [State management](#4-state-management)
5. [Subagents and hooks](#5-subagents-and-hooks)
6. [Configuration and consistency](#6-configuration-and-consistency)
7. [Worked example](#7-worked-example)
8. [Technical design decisions](#8-technical-design-decisions)
9. [Known gaps and limitations](#9-known-gaps-and-limitations)

### How to read claims in this guide

| Label | Meaning |
|---|---|
| **Enforced** | Code or Claude Code itself makes it happen. It holds even if the model gets it wrong. |
| **Instructed** | A Markdown file tells Claude to do it. It usually happens, but nothing stops a mistake. |
| **Tested** | I ran it and saw the result, in a throwaway clone or by feeding the guard sample input. |

Almost everything in the skills is *instructed*. The enforced parts are few, and [section 5](#5-subagents-and-hooks) and [section 6](#6-configuration-and-consistency) cover them.

### Quick key to the IDs

`nn` means none exist yet in CR-2026-0147. [Section 3](#3-artifacts-and-identifiers) has the full rules.

| ID | Stands for | Hint |
|---|---|---|
| **The change** | | |
| `CR-2026-0147` | Change Request | The piece of work the client asked for |
| **Intake** | | |
| `C-01` | Clarification | A question raised during intake review (example from CR-2026-0193) |
| `SF-1` | Standards-based Finding | The intake record misses something the client's standard expects |
| `AI-nn` | Artifact Inconsistency | Two pieces of client information conflict |
| `UR-1` | Known Unresolved item | Something the client already says is unknown |
| `DO-1` | Domain Observation | Worth asking about, but not a client fact |
| `EG-nn` | Enterprise Guidance gap | The client's own rules are missing or conflict |
| **Requirements** | | |
| `RD-10` | Requirements Discovery item | A question to the business, with its answer |
| `F01` | Feature | The capability being built |
| `F01-S01` | Story | One user story within the feature |
| `FB-01` | Feature Behaviour | Something the feature must do, at a high level |
| `BR-04` | Business Rule | A rule shared by the stories |
| `F01-S01-AC16` | Acceptance Criterion | A testable outcome within a story; `AC16` for short |
| `FAC-1` | Feature Acceptance Condition | A testable outcome for the whole feature |
| `EF-1` | Established Fact | A client fact listed in the readiness assessment |
| `AD-36` | Approved Decision | A client decision listed in the readiness assessment. **Not** an architecture decision |
| **Independent review** | | |
| `IR-001` | Independent Review run | One run of the reviewer |
| `IR-001-C02` | Review item | The letter gives the type: F defect, C clarification, G guidance gap, D domain observation, L deferred, Q question |
| **Current state** | | |
| `CS-02` | Current-State gap, the **client's** own | Something the client says isn't known yet about today's systems |
| `CSG-005` | Current-State Gap, found by **our workflow** | Same idea, but the skill spotted it |
| `CMP-04` | Component | A system that exists today |
| `IF-03` | Interface | A connection between systems that exists today |
| `SRC-25` | Source | A registered piece of evidence |
| `CON-01` | Constraint | A limit the client evidence states |
| `ASM-nn` | Assumption | Something assumed about today's systems |
| `RIM-11` | Requirements-to-Impact Mapping row | Links a requirement to the systems it touches |
| `EQ-nn` | Evidence Question | Asked only when design can't start without the answer |
| **Solution design** | | |
| `AD-05` | Architecture Decision | A design choice, with its options (`AD-05/A`, `/B`) |
| `SOI-03` | Solution Open Item | A question the design needs answered |
| `XA-03` | Cross-Artifact implication | "Another document may need to change" |
| `TR-11` | Traceability Row | Links a requirement to the design elements that meet it |
| `TCMP-nn` | Target Component | A proposed new system |
| `TIF-03` | Target Interface | A proposed new connection |
| `DRV-03` | Driver | Something that shapes the architecture |
| `SCON-04` | Solution Constraint | A limit on the design not already listed as a `CON` |
| `SASM-01` | Solution Assumption | Something the design assumes and needs validated |
| `RSK-04` | Risk | A design risk or issue |
| `REF-32` | Reference | A source registered by the design |

The repo doesn't spell out every abbreviation, so a few expansions (such as `CS`, `FAC` and `EF`) are my reading of how they're used.

### If you only remember five things

1. **The repository is the memory.** A skill works out where it is by reading files, not by remembering a conversation.
2. **An answer doesn't count until it's a file.** Client answers go into `enterprise-inputs/` first, and only then does a skill use them.
3. **Skills never call each other.** You start each one, and the previous one's files are its input.
4. **The checker compares text, not meaning.** PASS means "nothing it tracks has changed or broken", not "this is right".
5. **To refresh the CR-2026-0147 design, add `revise`.** The checker suggests the command without it, and that isn't enough ([why](#the-checkers-suggested-command-can-be-incomplete)).

---

## 1. Overall workflow

### The flow

```mermaid
flowchart TD
    EI[("enterprise-inputs/<br/>client evidence and rules")]
    A["/intake-review"]
    B["/requirements-elaboration"]
    R["requirements-reviewer<br/>(optional, on request)"]
    ACC{{"Business acceptance<br/>recorded as a file"}}
    C["/current-state-impact"]
    D["/target-state-solution-design"]
    STOP(["Stops: provisional design,<br/>ready for human review"])

    EI --> A
    A -->|"intake entry conditions met"| B
    B -->|"user asks for a review"| R
    R -->|"report"| B
    B -->|"ready for business review"| ACC
    ACC --> C
    C -->|"readiness permits options"| D
    D --> STOP
    D -.->|"business question"| EI
    EI -.->|"answer recorded, skills rerun"| B
```

The dotted loop isn't automatic. The design skill raises a question and stops. You get an answer, have it recorded, and rerun the affected skills.

### What gates each step

Each skill checks its own prerequisites. The previous skill doesn't "pass" anything forward. All of these gates are **instructed**.

| To start | The skill looks for | If it's missing |
|---|---|---|
| `intake-review` | A change folder containing an intake record | Stops, creates nothing |
| `requirements-elaboration` | *Client* evidence that the intake entry conditions are met. The intake assessment is context, not proof | Stops, creates nothing |
| `current-state-impact` | Accepted requirements, where the acceptance covers the *current* content, plus authoritative technical evidence | Stops, creates nothing |
| `target-state-solution-design` | The same acceptance, plus a complete current-state set whose outcome permits design work, plus applicable design standards | Stops, creates nothing |

### Who does what

| Actor | Responsibility |
|---|---|
| **You** | Start skills, relay client answers, approve review dispositions and baselines |
| **Main agent** (the Claude session, guided by [CLAUDE.md](CLAUDE.md)) | Records client evidence in `enterprise-inputs/`, delegates to the reviewer, runs the checker |
| **Skills** | Analyze, and write only their own files under `delivery/<CR-id>/` |
| **Reviewer subagent** | Writes one new advisory report |
| **Checker** | Compares files. Never edits delivery artifacts |

A skill isn't a separate process. Its instructions load into the main conversation, so the "main agent" and "the skill" are the same Claude wearing different hats. Only the reviewer runs in a separate context.

### Two kinds of folder

| Folder | Holds | Authority |
|---|---|---|
| [enterprise-inputs/](enterprise-inputs/) `templates`, `standards`, `guidance` | Reusable client rules | Client |
| [enterprise-inputs/changes/](enterprise-inputs/changes/) | Evidence for one change | Client |
| [delivery/](delivery/) | Our analysis, citing the above | Ours; never client evidence |

---

## 2. Skill-by-skill reference

### 2.0 Mechanics all four share

**Invocation.** Each [SKILL.md](.claude/skills/requirements-elaboration/SKILL.md) sets `disable-model-invocation: true`. Claude Code **enforces** this: Claude can't start the skill unless your message contains its slash command. That's also why a command pasted as plain text inside a longer message can misfire.

**Arguments.** Whatever follows the command replaces `$ARGUMENTS` in the skill text. There's no argument parser. Claude reads the text and validates the change ID by checking that the folder exists.

**Supporting files.** Only `SKILL.md` loads on invocation. Claude reads the linked files when the instructions point to them:

| Kind of file | Purpose | Example |
|---|---|---|
| `SKILL.md` | Procedure, hard stops, modes | [current-state-impact](.claude/skills/current-state-impact/SKILL.md) |
| Rules files | How to judge and classify | [classification.md](.claude/skills/current-state-impact/classification.md), [reasoning.md](.claude/skills/target-state-solution-design/reasoning.md) |
| Format contracts | Required structure of each output | [discovery-log.md](.claude/skills/requirements-elaboration/formats/discovery-log.md) |

**Shared rules** (all *instructed*):

- Hold no client rules. List and read the client's templates, standards and guidance on every run, and check that each applies to this classification and activity.
- Treat `enterprise-inputs/` as read-only.
- Cite evidence, or label the item unresolved. Don't invent people, dates or answers.
- Supersede old content; don't delete it.
- Write questions to a file *before* showing them to you.
- Stop at the end. Recommend a next activity, but don't start it.

**Non-conforming files.** Every skill stops if its existing outputs don't match its contract, rather than trying to repair them. This matters for [interrupted runs](#interrupted-runs).

---

### 2.1 intake-review

Files: [SKILL.md](.claude/skills/intake-review/SKILL.md) · [assessment-format.md](.claude/skills/intake-review/assessment-format.md) · [clarifications-format.md](.claude/skills/intake-review/clarifications-format.md)

```text
/intake-review CR-2026-0193
```

| Question | Answer |
|---|---|
| **Purpose** | Decide whether an intake record is ready for requirements elaboration, using the client's own standard |
| **Inputs** | The change folder, plus client intake template, readiness standard, classification model and guidance |
| **Outputs** | `intake-readiness-assessment.md` and `intake-review-clarifications.md`, directly under `delivery/<CR-id>/` |
| **IDs** | `C-01…` for clarifications. Observations use client categories, or the fallbacks `SF`, `AI`, `UR`, `DO`, `EG` |
| **Complete when** | The evidence supports a readiness conclusion and no Blocking or Potentially blocking question is open |
| **Handoff** | Non-blocking items are listed as "Carried forward". Elaboration reads them as context |
| **Needs your authorization** | Recording client answers or intake corrections. The skill only recommends them |

**Steps**

1. Check prerequisites and choose a mode.
2. Read the intake record and its classification.
3. Find the client material that applies.
4. Read all the change evidence, respecting superseded markers.
5. Assess each criterion in the client's wording. If the client states its own readiness position, compare the two and don't silently adopt either.
6. Classify observations.
7. Raise focused clarifications.
8. Write both files and report.

**The three statuses**

| Review status | Meaning |
|---|---|
| `Complete` | Readiness is determined. Non-blocking questions may still be open |
| `Awaiting clarification` | An open question is needed to determine readiness |
| `Blocked: governing criteria unavailable or unresolved` | No usable client standard, so there's no conclusion at all |

**Invoked again**

| Situation | What happens |
|---|---|
| Both files exist and a question is open | **Resume:** match new evidence to question IDs, check the respondent's authority, reassess only what's affected |
| You ask for a fresh review, or client material changed | **Reassessment:** rerun the steps, updating in place and keeping history |
| Both files exist, nothing is open, nothing changed | **Not defined.** CR-2026-0193 is in this state, because its only question (`C-01`) was withdrawn |
| Only one file exists | Stops as non-conforming |

> **CR-2026-0147 is a special case.** Its assessment was written before this skill existed and has no clarification log. Running `/intake-review CR-2026-0147` should stop without changing anything.

---

### 2.2 requirements-elaboration

Files: [SKILL.md](.claude/skills/requirements-elaboration/SKILL.md) · [review-findings.md](.claude/skills/requirements-elaboration/review-findings.md) · [working-checks.md](.claude/skills/requirements-elaboration/working-checks.md) · [formats/](.claude/skills/requirements-elaboration/formats/)

```text
/requirements-elaboration CR-2026-0147
/requirements-elaboration CR-2026-0147 approve IR-001-F01 and IR-001-G01
```

| Question | Answer |
|---|---|
| **Purpose** | Turn an accepted intake into a feature, stories and acceptance criteria through small rounds of questions |
| **Inputs** | The change folder, client templates and requirements standards, intake outputs (context), review reports (claims to verify) |
| **Outputs** | Five files under [requirements/](delivery/CR-2026-0147/requirements/): feature, user stories, discovery log, readiness assessment, and a review-findings tracker once a report has been processed |
| **IDs** | `RD`, `F01`, `FB`, `BR`, `F01-S01`, `F01-S01-ACn`, plus `EF-n` and `AD-n` inside the readiness assessment |
| **Complete when** | Maturity is *Accepted for solution assessment*, which needs acceptance recorded in the change folder by the right role |
| **Handoff** | Later skills read the package and check the acceptance record themselves |
| **Needs your authorization** | Dispositions of review findings, by finding ID. Raising a discovery item from a finding. Recording client evidence |

**Steps**

1. Check prerequisites and mode.
2. Confirm the intake entry conditions from client evidence.
3. Find the client material that applies.
4. Build the evidence base: facts, decisions, unknowns, participants.
5. Draft or update the feature and stories. Unknown behaviour becomes an "unresolved acceptance area", never a guessed criterion.
6. Raise a small round of `RD` questions, saved to the log first.
7. Track corrections needed in client-owned files.
8. Process independent review findings, if a report exists.
9. Run 13 working checks and update the readiness assessment.
10. Write and report.

**Maturity ladder**

| State | Needs |
|---|---|
| Discovery draft | Only evidence that existed before discovery |
| In elaboration | At least one recorded answer from someone with authority |
| Ready for business review | Every expectation supported except acceptance, with nothing blocking open |
| Accepted for solution assessment | All of that, plus recorded acceptance covering the current content |

**Maturity can go down.** If accepted content changes materially, the skill drops to *Ready for business review* and raises a blocking acceptance question. This happened with AC16 and AC17 ([section 7](#7-worked-example)).

**How review findings are processed**

```mermaid
flowchart LR
    A["New report found"] --> B["Evaluate each finding<br/>against client evidence"]
    B --> C["Write proposals<br/>to tracker only"]
    C --> D(["STOP for approval"])
    D -->|"you name finding IDs"| E["Apply approved<br/>corrections"]
    E --> F["Re-read and verify"]
    F --> G["Closed"]
```

- The first pass writes proposals to the tracker and changes no requirement because of them.
- "Continue" isn't approval. You must name the run or the finding IDs.
- Your approval can cover documentation fixes already supported by evidence. New business behaviour needs the business owner, and process questions need the Client Delivery Lead.

**Invoked again**

| Situation | What happens |
|---|---|
| Files exist | **Resume:** find new evidence, match it to `RD` items, check authority, update only what's affected |
| You ask for a fresh pass, or client rules changed | **Reassessment:** rerun the steps in place, keeping history |
| A review run is already `Processed` | Not re-evaluated. Only new approvals or evidence move it on |
| A review run is `In progress` | Finishes the findings that have no disposition yet |

---

### 2.3 current-state-impact

Files: [SKILL.md](.claude/skills/current-state-impact/SKILL.md) · [classification.md](.claude/skills/current-state-impact/classification.md) · [readiness.md](.claude/skills/current-state-impact/readiness.md) · [formats/](.claude/skills/current-state-impact/formats/)

```text
/current-state-impact CR-2026-0147
```

| Question | Answer |
|---|---|
| **Purpose** | Establish what exists today and where the change touches it, so design doesn't invent facts. It's an internal working step, not a client lifecycle stage |
| **Inputs** | Accepted requirements and the acceptance record, client technical evidence, design and readiness standards |
| **Outputs** | Six files under [current-state/](delivery/CR-2026-0147/current-state/): assessment, components, interfaces, two diagrams, readiness |
| **IDs** | `SRC`, `CMP`, `IF`, `CON`, `ASM`, `RIM`, `CSG`, `EQ`. Client gap IDs (`CS-01`…) are kept exactly as given |
| **Complete when** | Every gap is triaged and a readiness outcome is derived |
| **Handoff** | The design skill reads the inventories, gaps and outcome |
| **Needs your authorization** | Nothing inside the skill beyond starting it. Recording new evidence happens outside it |

**Steps**

1. Check prerequisites and mode.
2. Find the client material that applies.
3. Confirm the business baseline.
4. Register every source, with its authority and scope.
5. Build the component and interface inventories.
6. Write the assessment, including the requirements-to-impact mapping.
7. Draw the diagrams from the inventories only.
8. Triage every gap and derive readiness.
9. Run 10 consistency checks, write and report.

**Gap triage uses two questions**

- **T1:** Could the answer lead to a fundamentally different architecture?
- **T2:** Can we explore options safely without knowing the answer?

| T1 | T2 | Result |
|---|---|---|
| Yes or Unclear | No | Resolve before target-state design |
| Yes or Unclear | Yes | Resolve before dependent decision |
| No | Yes | May continue into a later activity, if client material allows |

The table doesn't define T1 = No with T2 = No.

**The outcomes**

| Outcome | Design can start? |
|---|---|
| Ready for target-state option analysis | Yes |
| Ready with material evidence gaps | Yes, with named decisions held open |
| Not ready for target-state design | No. Writes `EQ-nn` questions and pauses |

CR-2026-0147 is *Ready with material evidence gaps*. Only `CS-05` (is existing authentication enough?) is still "Resolve before dependent decision".

**Invoked again:** with all six files present, it resumes. It re-reads everything, looks for new evidence, updates only the affected entries, and marks resolved gaps as resolved instead of removing them. If the acceptance no longer covers the current requirements, it stops without changing anything.

---

### 2.4 target-state-solution-design

Files: [SKILL.md](.claude/skills/target-state-solution-design/SKILL.md) · [reasoning.md](.claude/skills/target-state-solution-design/reasoning.md) · [readiness.md](.claude/skills/target-state-solution-design/readiness.md) · [formats/](.claude/skills/target-state-solution-design/formats/)

```text
/target-state-solution-design CR-2026-0147
/target-state-solution-design CR-2026-0147 revise
/target-state-solution-design CR-2026-0147 adr AD-01
```

| Question | Answer |
|---|---|
| **Purpose** | Propose one coherent, provisional target design, with alternatives and trade-offs |
| **Inputs** | Accepted requirements, all current-state artifacts, change evidence, client design template and standards |
| **Outputs** | Five files under [solution-design/](delivery/CR-2026-0147/solution-design/): design, two diagrams, readiness, open items. Optionally `adr-AD-nn.md` |
| **IDs** | `REF`, `DRV`, `SCON`, `SASM`, `AD`, `TCMP`, `TIF`, `TR`, `RSK`, `SOI`, `XA`. Reuses `CMP` and `IF` for existing things |
| **Complete when** | The self-check gives an outcome and the open items are saved. Never "approved" |
| **Handoff** | Stops for human review. There's no next skill |
| **Needs your authorization** | `revise` after the first revision. `adr AD-nn` to create a separate decision record |

**Steps**

1. Verify prerequisites.
2. Read and register the evidence.
3. Identify drivers and constraints, and give every current-state gap a disposition.
4. Identify the material choices.
5. Evaluate genuine alternatives.
6. Develop one coherent solution and trace it to requirements.
7. Write the design, then the diagrams from it.
8. Run 14 consistency checks, then the readiness self-check.
9. Pick the few clarifications that could change the architecture, and save them.
10. Report and stop.

**Modes**

| Mode | When | Effect |
|---|---|---|
| **New** | No files exist | Full workflow |
| **Hold** | Files exist, no new evidence, no instruction | Reports status, changes nothing |
| **Revision** | New inputs exist *and* the one cycle hasn't been used, **or** you pass `revise` | Updates only what's affected |
| **ADR** | You pass `adr AD-nn` | Creates that record only |

**One-cycle limit.** The skill supports one clarification-and-revision cycle. That's a lab boundary, not client policy. CR-2026-0147 has used it (`Revision completed 2026-12-04`), so any later update needs `revise`.

**Stale-evidence stop.** A *new* pass stops if the change folder holds technical evidence the current-state skill hasn't registered. A *revision* skips that stop. It cites the evidence directly and logs an `XA` item recommending a current-state refresh.

---

## 3. Artifacts and identifiers

### How IDs work

There's no ID generator, counter file or lock. Claude reads the defining file, sees the highest number, and uses the next one.

| Property | How it's handled |
|---|---|
| **Next number** | Instructed: read the file and continue the sequence |
| **Never reuse or renumber** | Instructed |
| **No duplicates** | Checked by code for the nine families below, in their defining file only |
| **References resolve** | Checked by code for the same nine, within the scope shown below |
| **Scope** | One change request. `RD-01` in another change is a different item |

All of these are **workflow keys**. They aren't client or Jira identifiers.

### The nine checked families

| ID | Meaning | Format | Defined in | Definition the checker looks for | Where references are checked |
|---|---|---|---|---|---|
| **AC** | Acceptance criterion | `F01-S01-AC1` | [user-stories.md](delivery/CR-2026-0147/requirements/user-stories.md) | Bullet: `- **F01-S01-AC1:` | All three families |
| **BR** | Business rule | `BR-01` | [feature.md](delivery/CR-2026-0147/requirements/feature.md) | Bullet: `- **BR-01` | All three families |
| **RD** | Requirements discovery item | `RD-01` | [requirements-discovery-log.md](delivery/CR-2026-0147/requirements/requirements-discovery-log.md) | Heading: `## RD-01:` | All three families |
| **CSG** | Current-state gap found by the workflow | `CSG-001` | [current-state-assessment.md](delivery/CR-2026-0147/current-state/current-state-assessment.md) | Table row: `\| CSG-001 \|` | Current state, design |
| **CMP** | Existing component | `CMP-01` | [current-state-components.md](delivery/CR-2026-0147/current-state/current-state-components.md) | Heading: `### CMP-01:` | Current state, design |
| **IF** | Existing interface | `IF-01` | [current-state-interfaces.md](delivery/CR-2026-0147/current-state/current-state-interfaces.md) | Heading: `### IF-01:` | Current state, design |
| **SOI** | Solution open item | `SOI-01` | [solution-open-items.md](delivery/CR-2026-0147/solution-design/solution-open-items.md) | Table row: `\| SOI-01 \|` | Design only |
| **XA** | Cross-artifact implication | `XA-01` | [solution-open-items.md](delivery/CR-2026-0147/solution-design/solution-open-items.md) | Table row: `\| XA-01 \|` | Design only |
| **AD** | Architecture decision | `AD-01`, options `AD-01/A` | [solution-design.md](delivery/CR-2026-0147/solution-design/solution-design.md) | Heading: `### AD-01 ` | Design only |

References are checked in the defining family and everything downstream of it, never upstream. **Tested:** a made-up `SOI-99` in a current-state file passes unnoticed.

### Each family in detail

| ID | Points to | When it changes | In CR-2026-0147 |
|---|---|---|---|
| **AC** | `BR`, `FB`, and the `RD` decision behind it | Struck through and marked superseded; the number is kept | 17 numbers, 15 current. AC3 → AC9 and AC10. AC6 → AC11 |
| **BR** | `RD` decisions and client files | Kept and marked superseded, with date and cause | BR-01 to BR-05. BR-04 covers what happens to the existing card |
| **RD** | Affected ACs and BRs, client response files, follow-on RDs, sometimes `IR` or `SOI` | Status moves from Open to Answered, Superseded or Withdrawn. Never deleted | RD-01 to RD-24. Open: RD-08, RD-09, RD-15, RD-20 |
| **CSG** | `CMP`, `IF`, `RIM`, `SRC` | Marked Resolved with source and date; the row stays | CSG-001 to CSG-005. CSG-005 is resolved |
| **CMP** | `SRC`, `CON`, `RIM`, gaps | Key kept; superseded entries move to History | CMP-01 to CMP-08. CMP-04 is the Debit Card Management Platform |
| **IF** | Source and target `CMP`, gaps | Same as CMP | IF-01 to IF-08. IF-04 was replaced by IF-08 and survives only in History |
| **SOI** | `AD`, gaps, requirements, the authority who can answer | Open → Answered or Withdrawn. Leftovers get a new number | SOI-01 to SOI-11. The unanswered part of SOI-02 became SOI-08 |
| **XA** | The artifact the design may not edit, and who owns it | Open → Resolved or Closed, or updated in place | XA-01 to XA-05. XA-01 closed, XA-03 resolved |
| **AD** | `DRV`, `SOI`, `SASM`, gaps, `REF` | Updated in place; old positions go to History | AD-01 to AD-07, all still *Proposed* |

**SOI or XA?** An `SOI` is a question the *design* needs answered. An `XA` says *another artifact* may need to change. One issue can create both: SOI-03 asked the business question, and XA-03 flagged that the requirements might need an update.

### Other identifiers (not checked by code)

| Where | IDs |
|---|---|
| Intake | `C` clarification · `SF` standards finding · `AI` inconsistency · `UR` known unresolved · `DO` domain observation · `EG` guidance gap |
| Requirements | `F01` feature · `F01-S01` story · `FB` feature behaviour · `FAC` feature-level acceptance condition · `EF`, `AD` facts and *approved decisions* in the readiness assessment |
| Review | `IR-001` run · `IR-001-F01` finding, where the letter is F defect, C clarification, G guidance gap, D domain observation, L deferred, Q question |
| Current state | `SRC` source · `CON` constraint · `ASM` assumption · `RIM` requirement-to-impact row · `EQ` evidence question |
| Design | `REF` reference · `DRV` driver · `SCON` constraint · `SASM` assumption · `TCMP`, `TIF` proposed component or interface · `TR` traceability row · `RSK` risk |
| Client-owned | `CS-01` to `CS-06`, the client's own gap IDs |

### Lookalikes that will confuse you

| These look related | But |
|---|---|
| `AD-05` in the design, `AD-36` in the [readiness assessment](delivery/CR-2026-0147/requirements/requirements-readiness-assessment.md) | Architecture decision vs. approved client decision. **Same prefix, different families** |
| `CS-01`, `CSG-001` | Client's gap vs. a gap the workflow found |
| `F01`, `IR-001-F01` | Feature vs. review finding |
| `C-01`, `IR-001-C01` | Intake clarification vs. review finding |
| `IF-01`, `TIF-01` | Existing interface vs. proposed one |

The `AD` clash is a real trap. **Tested:** citing the requirements' `AD-36` in the solution design is reported as a broken reference.

---

## 4. State management

### Two kinds of memory

| | Repository files | Conversation history |
|---|---|---|
| **Survives a new session** | Yes | No, unless you resume that conversation |
| **Survives a long conversation** | Yes | Gets summarized, so detail is lost |
| **Counts as client evidence** | Only under `enterprise-inputs/` | Never |
| **Visible to the reviewer subagent** | Yes | No |
| **Versioned** | Yes, once committed | No |

One deliberate exception: your approval of a *review disposition* can come from the chat. The skill then writes it into the tracker, labelled "user instruction in session", so it becomes file state too.

**Long sessions:** `SKILL.md` stays in the conversation after invocation, but compaction keeps only the first 5,000 tokens of each skill. For a long run, a fresh session per skill is safer, and the design supports that.

### Where the state lives

| To find out | Look at |
|---|---|
| Is intake done? | `Review status` in the intake assessment |
| What are we waiting on from the business? | Open `RD` items in the discovery log |
| Are requirements accepted? | `Maturity` in feature and stories, *and* the client's [business-acceptance.md](enterprise-inputs/changes/CR-2026-0147/business-acceptance.md) |
| Were review findings handled? | Run and finding status in [review-findings-tracker.md](delivery/CR-2026-0147/requirements/review-findings-tracker.md) |
| Can design start? | `Readiness outcome` in [current-state-readiness.md](delivery/CR-2026-0147/current-state/current-state-readiness.md) |
| Can the design be revised without `revise`? | `Clarification cycle` in [solution-open-items.md](delivery/CR-2026-0147/solution-design/solution-open-items.md) |
| What upstream text was last baselined? | [baselines/](delivery/CR-2026-0147/baselines/) |

### How a fresh session picks up

1. You run the skill with a change ID.
2. Claude reads the existing outputs and works out the mode.
3. It re-reads the client rules and the change folder.
4. It compares what's there with the `Last updated` date and the sources already registered.
5. It matches new evidence to open IDs and updates only those parts.

Step 4 is judgment, not a hash comparison. Dates have no time of day, and several passes ran on 2026-12-03, so the date alone can't tell you what's new.

### Resume, rerun, refine, regenerate

| Skill | Resume | Rerun with nothing new | Refine | Regenerate from scratch |
|---|---|---|---|---|
| **intake-review** | When a question is open | Undefined if nothing is open | Reassess affected criteria | No mode. "Reassessment" updates in place |
| **requirements-elaboration** | Whenever files exist | Reloads, reports, has nothing to update | Update only affected sections | No mode. "Reassessment" updates in place |
| **current-state-impact** | When all six files exist | Reloads, reports, has nothing to update | Update only affected entries | No mode. You can ask for a fresh pass |
| **target-state-solution-design** | Through Revision | **Hold:** explicitly changes nothing | One cycle, then `revise` | No mode |

No skill throws its output away and starts again. To force that, you'd remove the output folder yourself and run the skill in New mode, losing the in-file history (Git would still have it).

### Interrupted runs

Nothing is transactional. What happens depends on where it stopped:

| Interrupted | Result on the next run |
|---|---|
| Before any file was written | Starts as New |
| **During a first run, with some files written** | **Usually stops as non-conforming**, because an incomplete set is treated as invalid |
| While processing review findings | Recoverable: the run is marked `In progress` |
| While updating existing files | Looks like a normal resume. Nothing flags a half-finished update |
| While paused for a client answer | Designed for this. Record the answer, run the skill again |

For a half-finished run, start with `git status` and `git diff`. Then finish it in the same conversation, or restore the last good version and rerun. Committing between skills makes this easy.

---

## 5. Subagents and hooks

### 5.1 The requirements reviewer

Defined in [requirements-reviewer.md](.claude/agents/requirements-reviewer.md). It gives a second opinion from a context that didn't write the requirements.

**How to start it:** ask by name, for example:

```text
Use the requirements-reviewer agent to independently review CR-2026-0147.
```

The description tells Claude to use it *only* when you explicitly ask. That's **instructed**. Agents have no equivalent of the skills' invocation lock here.

**What crosses the boundary**

| Goes in | Doesn't go in | Comes back |
|---|---|---|
| The agent's own instructions | Conversation history | A short summary |
| The delegation prompt (change ID, optional commit) | Skills already loaded | The report, as a file |
| `CLAUDE.md` and a Git status snapshot | Files the main agent has read | |

**How it stays independent**

- **Enforced:** separate context, and only the Read, Glob, Grep and Write tools. No shell, no Edit.
- **Instructed:** don't read the workflow's own readiness assessment until findings are final, don't read the content of earlier reports, and treat claims like "all checks pass" as things to verify.

It isn't a different model or a human. It can share the main agent's blind spots.

**What happens to the report:** nothing automatic. The next `/requirements-elaboration` run finds it and proposes dispositions.

### 5.2 The write guard (Claude Code PreToolUse hook)

Script: [requirements-reviewer-write-guard.ps1](.claude/hooks/requirements-reviewer-write-guard.ps1). It's declared in the agent's frontmatter, so it's active only while that agent runs. The repo has no `.claude/settings.json`, so there are no session-wide hooks.

**Mechanism**

1. The reviewer tries to call Write, Edit or NotebookEdit.
2. Claude Code pauses the call and sends its details to the script as JSON.
3. The script exits `0` (continue) or `2` (block). On a block, the agent sees the reason.

**What it checks, in order:** the caller is exactly `requirements-reviewer` · the tool is `Write` · the path is absolute and inside the repo · it matches `delivery/<CR-id>/requirements-reviews/independent-review-NNN.md` · that change exists in `enterprise-inputs/changes/` · the file doesn't exist yet.

**Tested** by feeding it sample JSON:

| Attempt | Result |
|---|---|
| New `independent-review-002.md` | Allowed |
| Overwrite `independent-review-001.md` | Blocked |
| Write `requirements/feature.md` | Blocked |
| Use Edit | Blocked |
| Agent name in the wrong case | Blocked |
| Empty input | Blocked |
| `independent-review-999.md` for CR-2026-0193 | **Allowed** |

The last row shows the limit. The guard controls *where* the agent writes, not whether the number is next, the change is the one you asked about, or the content is any good.

**Other limits**

- It guards only this agent. The main agent and the skills can write anywhere your permissions allow.
- **It needs workspace trust.** Claude Code skips a project agent's hooks until you accept the trust dialog for the folder, and the agent still runs.
- **It needs a recent Claude Code.** `onFailure: block` makes a crash or timeout block the write. The docs say it requires v2.1.295 or later. Without it, a hook that fails to start lets the write through.
- It's Windows-specific (`powershell` and backslash paths).
- The repo contains no tests for it.

### 5.3 The Git pre-commit hook

Script: [.githooks/pre-commit](.githooks/pre-commit). This is a **Git** hook. It has nothing to do with Claude Code and runs for any commit, whoever makes it.

```bash
git config core.hooksPath .githooks          # turn on (per clone; already on here)
git config --unset core.hooksPath            # turn off
SKIP_CONSISTENCY_HOOK=1 git commit -m "..."  # skip once
```

**Trigger:** at least one staged file under `delivery/<anything>/requirements/`. Otherwise it exits silently, so design-only, current-state-only and config-only commits aren't checked.

**What it runs**

```bash
python tools/check-consistency.py check --cr <CR-id> --source index --format summary --block-on staged
```

`--source index` checks what you're about to commit, not unsaved or unstaged work. The config also comes from the index, but the checker script itself runs from your working tree.

| Situation | Commit |
|---|---|
| Error located in a staged file | **Blocked** |
| Invalid config (and requirements are staged) | **Blocked** |
| STALE or UNBASELINED | Allowed, with a warning |
| Error in a file that isn't staged | Allowed, with an error shown |
| Python or PyYAML missing, or the checker can't run | Allowed, with a warning |

**Blind spots**, all **tested**:

| Action | Result |
|---|---|
| Delete `feature.md` | Blocked, as you'd expect |
| Delete the *whole* `requirements/` folder | **Allowed.** It reports 90 errors, but none is located in a staged file |
| Delete another change's whole folder in the same commit as a broken link | **Allowed.** The checker can't run for the missing change, so it skips them all |
| Commit a broken config on its own | **Allowed.** The hook doesn't trigger |

### 5.4 Comparing the two hooks

| | Write guard | Pre-commit |
|---|---|---|
| Run by | Claude Code | Git |
| When | Before one agent's write | Before a commit |
| Protects against | The reviewer editing things | Committing broken requirements |
| If it can't decide | Blocks (*fail closed*) | Allows (*fail open*) |
| Bypass | Run untrusted, or edit the agent file | `--no-verify`, or the skip variable |

The opposite defaults make sense. A blocked review costs a retry, while a broken Python install shouldn't stop you committing.

---

## 6. Configuration and consistency

### 6.1 The configuration

[config/delivery-workflow.yaml](config/delivery-workflow.yaml) describes structure only. It contains no client rules.

```yaml
families:
  current-state:
    path: current-state                        # folder under delivery/<CR-id>/
    producer: current-state-impact             # skill named in follow-ups
    depends_on: [requirements]                 # upstream families
    checks: [presence, links, ids, freshness]
    required: [current-state-assessment.md, ...]
    ids:
      - name: current-state-gap
        pattern: 'CSG-\d{3}'
        defined_in: current-state-assessment.md
        definition: '^\|\s*{id}\s*\|'
```

```mermaid
flowchart LR
    R["requirements"] --> C["current-state"]
    R --> T["target-state<br/>(folder: solution-design)"]
    C --> T
```

The config is [validated first](tools/check-consistency.py#L269): unknown keys, bad patterns, unknown dependencies and cycles all stop the run with exit code 2.

**Not tracked:** `enterprise-inputs/`, the intake files, `requirements-reviews/` and `requirements-change-verification/`.

### 6.2 The four checks

| Check | What it does | Problems it reports |
|---|---|---|
| [**presence**](tools/check-consistency.py#L470) | Required files exist | `MISSING_ARTIFACT` (error), `NOT_STARTED` (info, when the whole folder is absent) |
| [**links**](tools/check-consistency.py#L511) | Relative link targets exist. Ignores URLs and code blocks | `BROKEN_REFERENCE`: error for a missing file, warning for a missing heading |
| [**ids**](tools/check-consistency.py#L575) | Each ID is defined once and references resolve | `DUPLICATE_ID`, `BROKEN_REFERENCE` (errors) |
| [**freshness**](tools/check-consistency.py#L647) | Upstream text still matches the baseline | `STALE`, `UNBASELINED` (warnings) |

**ID details worth knowing**

- An ID found only in a History section or a quote still counts as defined. That's why references to retired `IF-04` pass.
- Only full IDs are matched. "AC16" on its own is ignored; `F01-S01-AC16` is checked.
- Two-digit patterns stop at 99. **Tested:** an undefined `RD-99` is caught, but an undefined `RD-100` is silently ignored.

### 6.3 Baselines and hashes

A baseline is a JSON snapshot in [baselines/](delivery/CR-2026-0147/baselines/). It says: *when this downstream family was last recorded, its files and its upstream files had these fingerprints.* Only families with an upstream have one, so `requirements` doesn't.

Each file gets two SHA-256 hashes, [computed here](tools/check-consistency.py#L213):

| Hash | Covers | Purpose |
|---|---|---|
| **full** | All the text | Did anything change? |
| **substantive** | The text minus `History` sections and `**Last updated:**` lines | Did anything that matters change? |

Both ignore Windows/Unix line-ending differences.

| Full | Substantive | Verdict |
|---|---|---|
| Same | Same | PASS |
| Different | Same | PASS, noted as bookkeeping only |
| Different | Different | STALE |

Adding or removing an upstream file also counts as STALE. Git commit dates appear as context but never decide freshness.

"Substantive" is a text rule, not a judgment. **Tested:** changing only the `Workflow status` line in the requirements readiness assessment makes both downstream families STALE. In the other direction, a real requirement hidden in a History section would be missed.

### 6.4 What the results mean

| Result | Means | Doesn't mean |
|---|---|---|
| **PASS** | Upstream text matches the baseline | The downstream artifact is correct, or ever reflected that text |
| **STALE** | Upstream text changed since the baseline | The downstream artifact is wrong |
| **UNBASELINED** | There's nothing to compare with | Anything is broken |

**How downstream impact is detected.** The checker compares each dependency separately, so one requirements edit produces:

| Dependency | Result |
|---|---|
| current-state ← requirements | STALE |
| target-state ← requirements | STALE |
| target-state ← current-state | PASS, with a note that current-state is itself stale |

After you refresh current-state, the third one becomes STALE too, because its upstream has now changed. It works at family level: the checker tells you *which file* changed, not which component or decision is affected. Working that out is the skill's job.

### 6.5 Commands

```bash
# Check one change
python tools/check-consistency.py check --cr CR-2026-0147

# Full detail, as CLAUDE.md asks Claude to use
python tools/check-consistency.py check --cr CR-2026-0147 --format json

# Record a baseline after a real refresh
python tools/check-consistency.py record-baseline --cr CR-2026-0147 \
  --family current-state --basis refreshed --user-authorized
```

| Exit code | `check` | `record-baseline` |
|---|---|---|
| 0 | No blocking errors (warnings are fine) | Recorded |
| 1 | Blocking errors | Refused |
| 2 | Invalid config | Invalid config |
| 3 | Couldn't run, or bad arguments | Couldn't run, or bad arguments |

**Choosing a basis**

| Basis | Use when | The code requires |
|---|---|---|
| `attested-existing` | Adopting the checker on existing work | A note, and no earlier baseline |
| `refreshed` | The skill has updated the downstream files | A substantive downstream change since the last baseline (or since HEAD if there's none) |
| `reviewed-no-change` | You checked, and no update is needed | A note, and an earlier baseline |

Both current baselines are `attested-existing`, recorded on 2026-12-06. They mark a starting point. They don't prove the design was in sync at that moment.

### 6.6 Resolving a finding

1. Read what changed: `git diff` on the files listed.
2. Decide whether it matters downstream.
3. **If it does,** rerun `current-state-impact`, check the result, and record `refreshed`. Then do the same for the design.
4. **If it doesn't,** record `reviewed-no-change` with a note saying why.
5. Run the check again, and commit the baseline together with the artifacts.

Work upstream to downstream. A target-state baseline snapshots requirements *and* current-state together, so recording it too early means doing it twice.

For errors (broken links, duplicate IDs), fix the text. Baselines don't affect them.

#### The checker's suggested command can be incomplete

| Checker suggests | Problem | Do this |
|---|---|---|
| `/target-state-solution-design CR-2026-0147` when STALE | The one revision cycle is used, so new inputs alone don't trigger a revision | Add `revise` |
| Rerun the skill when a current-state or design file is missing | The skill stops on an incomplete set | Restore the file from Git first |

### 6.7 Where a human is required

| Action | Control | Strength |
|---|---|---|
| Starting a skill | `disable-model-invocation` | **Enforced** |
| Recording a baseline | `--user-authorized` flag | **Partly.** The flag is required, but the code can't tell whether you really agreed |
| Claiming `refreshed` | Downstream text must have changed | **Partly.** Any substantive edit satisfies it |
| Approving review dispositions | You name the IDs | Instructed |
| Business acceptance | A record in `enterprise-inputs/` | Instructed |
| Changing client evidence | Client authority only | Instructed |

`reviewed-no-change` can be recorded even when nothing is stale (**tested**). The note is the only safeguard, so write a useful one.

### 6.8 The tests

[test_check_consistency.py](tools/tests/test_check_consistency.py) has 27 tests covering hashing, config validation, each check, the baseline lifecycle and the Git hook. Each integration test works in a temporary clone, so your repo isn't touched.

```bash
python -m unittest discover -s tools/tests -v
```

**They currently fail, but the checker isn't the cause:**

| Where I ran them | Result |
|---|---|
| The repo just before the tooling was committed (`17c7d2e` plus the tooling files) | 27 of 27 pass |
| Today's repo | 23 run, 22 errors |

The test setup assumes the tooling is uncommitted and no baselines exist. Once both were committed, the setup had nothing to commit and broke. The likely fix is to allow an empty setup commit and remove the baselines inside each test clone. I haven't made that change. Allowing the empty commit on its own still left 17 failures.

---

## 7. Worked example

CR-2026-0147 lets customers replace a debit card through digital banking. This follows one question through every part of the system:

> *A stolen card has been disabled, but the replacement request then fails. What do we tell the customer?*

### The timeline

**1. Requirements settle the normal case (2026-11-30 to 12-01)**

- `RD-10` asks how damaged, lost and stolen cards differ. The business owner, Maya Shah, decides.
- That becomes rule `BR-04`: once a lost or stolen replacement is *accepted*, the old card must no longer work.
- `F01-S01-AC8` and `AC15` make it testable. `AC14` covers failure, but only says to guide the customer to assisted service.

**2. The independent review gets close (12-01)**

- [IR-001](delivery/CR-2026-0147/requirements-reviews/independent-review-001.md) raises 12 tracked items, none blocking.
- `IR-001-C02` questions treating "submitted" and "accepted" as the same moment. That's right next to our problem, because the trouble starts when those moments come apart.
- Maya Shah places that distinction in later solution work, and the finding is marked Deferred.
- `IR-001-F01` shows the full correction loop: stale wording in `RD-13` was found, approved by ID, fixed, verified and closed.

**3. The business accepts (12-01)**

- `RD-21` asks for acceptance, which is recorded in [business-acceptance.md](enterprise-inputs/changes/CR-2026-0147/business-acceptance.md). Maturity becomes *Accepted for solution assessment*.

**4. Current state finds the hole (12-03)**

- The first pass records the client's own gap `CS-02`: is disabling the card and accepting the request a single transaction?
- [Technical clarification](enterprise-inputs/changes/CR-2026-0147/current-state-technical-clarification.md) arrives. On the second pass, the evidence shows the card can be disabled while acceptance fails.
- The requirements don't say what to tell the customer, so the skill logs **`CSG-005`** against `CMP-04` and `IF-03`. It doesn't propose an answer.

**5. Design turns it into a question (12-03)**

- **`SOI-03`** asks for a business decision.
- **`XA-03`** flags that the requirements may need to change.
- **`AD-05`** holds the design options open.

**6. The business decides (12-03)**

- The answer is recorded in [solution-design-clarification.md](enterprise-inputs/changes/CR-2026-0147/solution-design-clarification.md#soi-03-customer-outcome-after-partial-failure), along with authorization for a targeted change.

**7. Requirements change, and acceptance is re-earned (12-03)**

- `RD-22` brings the decision into the log. **`AC16`** and **`AC17`** are added.
- Maturity **drops** to *Ready for business review*.
- Maya Shah's acceptance has three conditions:

| Condition | Evidence | Tracked by |
|---|---|---|
| 1. The criteria match the decision | [Elena Park's verification](enterprise-inputs/changes/CR-2026-0147/soi-03-refinement-verification.md) | `RD-23` |
| 2. Nothing else changed | [Git comparison](delivery/CR-2026-0147/requirements-change-verification/soi-03-package-comparison.md), which Maya Shah accepted as sufficient | `RD-24` |
| 3. The business analyst verifies and records it | The same verification | `RD-23` |

- Elena Park's verification didn't cover condition 2. The skill noticed and raised `RD-24` rather than assuming. Once Maya Shah confirmed, maturity returned to *Accepted*.

**8. Downstream catches up (12-04)**

- Current state, third pass: `CSG-005` is resolved and `RIM-11` maps the new criteria to components.
- Design revision: `SOI-03` is answered, `XA-03` is resolved, and `TR-08` and `TR-11` trace AC16 and AC17.
- `AD-05` recommends options B and C together: read the card's real status and tell the customer only what's confirmed, and refer the case to Card Servicing Operations.
- New details become `SOI-10` (how the referral works) and `SOI-11` (whether the status can be shown as confirmed).

**9. The checker arrives (12-06)**

- It was built *after* all this, so it played no part in catching the issue. Its baselines record where things ended up.

### The thread in one picture

```mermaid
flowchart TD
    BR4["BR-04, AC8, AC15<br/>normal case"] --> CSG5["CSG-005<br/>requirements gap found"]
    CS2["CS-02 (client gap)<br/>technical evidence"] --> CSG5
    CSG5 --> SOI3["SOI-03<br/>business question"]
    CSG5 --> XA3["XA-03<br/>requirements may change"]
    SOI3 --> DEC["Maya Shah's decision<br/>(client evidence file)"]
    DEC --> RD22["RD-22"]
    RD22 --> AC["AC16, AC17"]
    AC --> ACC["RD-23, RD-24<br/>acceptance confirmed"]
    ACC --> DONE["CSG-005 resolved<br/>XA-03 resolved"]
    ACC --> AD5["AD-05 = B + C"]
    AD5 --> NEW["SOI-10, SOI-11<br/>detail still open"]
```

### What if AC17 changed today?

I tried it in a throwaway clone by editing AC17:

1. The commit triggers the pre-commit hook, because a requirements file is staged.
2. It reports `current-state` and `target-state` as STALE against requirements.
3. The commit goes through, because STALE is a warning.

To resolve it, you'd then:

1. Run `/requirements-elaboration CR-2026-0147` and get the change accepted. Otherwise both downstream skills should stop, because the acceptance no longer covers the content.
2. Run `/current-state-impact CR-2026-0147`, then record its baseline.
3. Run `/target-state-solution-design CR-2026-0147 revise`, then record its baseline.

The checker would never tell you that AC17 affects `AD-05`. You'd find that in the design's traceability table, at `TR-11`.

### Other threads to follow for practice

| Start | Follow | Status |
|---|---|---|
| `IR-001-C01`: damaged-card wording is vague | → `XA-02` → `SOI-08` → `AD-03` | Open |
| `RD-09`: control implications | → `CS-05` → `SOI-04` → `AD-06` → `SOI-09` | Open, needs formal control assessment |
| `IR-001-C02`: submitted vs. accepted | → `XA-04` → `AD-04` | Proposed, to confirm at architecture review |
| `RD-08`: impacted systems | → `XA-05` | The design has the information; the log still shows it open |

---

## 8. Technical design decisions

The repo has no decision log for the lab itself. These reasons are inferred from how it's built, so correct any that don't match what you had in mind.

### Skills or subagents?

| | Skill | Subagent |
|---|---|---|
| Context | Shares your conversation | Fresh and separate |
| Good for | Interactive work that pauses for answers | Independent judgment |
| Used for | The four delivery activities | Requirements review |

Elaboration needs back-and-forth with you. A review needs the opposite: a reader who hasn't absorbed the author's reasoning.

**Trade-off:** skills share one context, so nothing technical stops one from editing another's files.

### Hooks or instructions?

Use a hook when the rule is mechanical and breaking it would do real damage. Use instructions when the rule needs judgment.

- *"Only create a new file in this folder"* is a path test, so it's a hook.
- *"Don't state more than the evidence supports"* needs reading comprehension, so it's an instruction.

**Trade-off:** some mechanical rules are still only instructions. "Skills don't write to `enterprise-inputs/`" is the biggest. It's hard to hook simply, because the main agent legitimately writes there, in the same session.

### Python or LLM reasoning?

| Python | LLM |
|---|---|
| Did this file change? | Does the change matter? |
| Does `BR-04` exist? | Does the design satisfy `BR-04`? |
| Same answer every time | Handles ambiguity |

The checker made about 3,300 ID reference checks and 724 link checks for CR-2026-0147 in one run. That's tedious and unreliable for a model, and easy for code.

**Trade-off:** a green result looks more reassuring than it is. The tool prints a reminder each time.

### YAML or hardcoded?

Families, dependencies and ID patterns are likely to change as the workflow grows. Keeping them in YAML means a new artifact family needs no Python change, as long as the four existing checks are enough.

**Trade-off:** the patterns must match what the skills write, and nothing links the two. Some contracts don't specify the exact line format the checker expects, such as the `### AD-nn` headings. A reformatted file could break the ID check without being wrong.

### Files or conversation memory?

- Client answers can take days, and a conversation may not last that long.
- Files can be diffed, reviewed and cited.
- A fresh session or a subagent can start from the same facts.

**Trade-off:** volume. The discovery log alone is about 120 KB, every resume re-reads a lot, and superseded text sits next to current text.

---

## 9. Known gaps and limitations

### Worth fixing first

| Gap | Effect | Possible fix |
|---|---|---|
| Test suite assumes uncommitted tooling | Tests can't catch regressions | Update the test setup ([6.8](#68-the-tests)) |
| STALE follow-up omits `revise` | The suggested command doesn't refresh the design | Mention it in the follow-up, or let the skill treat STALE as a reason to revise |
| `AD` means two things | Confusing, and a false broken reference | Rename the readiness assessment's prefix |
| Deleting the whole `requirements/` folder isn't blocked | A serious mistake gets through with only printed errors | Treat a removed family as blocking |

### Enforcement gaps

- Nothing technical stops a skill from writing to `enterprise-inputs/` or to another skill's folder.
- `--user-authorized` records a claim, not proof.
- Git hooks are opt-in per clone and easy to bypass. There's no CI backstop.
- The write guard needs workspace trust, Windows and a recent Claude Code version.

### Detection gaps

- New or changed client evidence isn't tracked by the checker. Skills find it by reading.
- References from upstream to downstream aren't checked, and neither are most ID families.
- Commits that touch only current-state or design files aren't checked.
- Reusing a retired number isn't caught if the old entry survives only in History.

### Workflow gaps

- `intake-review` has no defined mode for "complete, nothing open, nothing changed".
- Gap triage doesn't define T1 = No with T2 = No.
- A first run that's interrupted partway usually needs manual cleanup.
- There are no automated tests of the skills themselves.

### Not built

Control assessment, detailed design, implementation, testing and release. Also CI, Jira or Confluence integration, and automatic chaining of skills. Only one client and one change classification have been tried, so adapting to a second client is untested.
