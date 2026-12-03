# Gap triage, readiness and consistency checks

Readiness here is a **workflow view of whether target-state design can begin**. It is not client architecture approval and not a client readiness decision. Client readiness material that applies to this change is used to triage gaps; if the client defines terminology for readiness to begin target-state design, use it instead of the outcomes below.

## 1. Gap triage

Read the applicable client design and readiness standards at runtime (their treatment of unknowns, assumptions and open items, and which items may remain open into later activities). Triage **every** gap in the assessment's gap register with two tests:

- **T1 — Architecture-shaping:** could resolving it reasonably cause the organization to choose a fundamentally different architecture? *Yes / No / Unclear*, with a reason.
- **T2 — Safe option analysis:** can meaningful target-state option analysis proceed with the gap open, without inventing a current-state fact? *Yes / No*, with a reason.

Then assign one triage result (workflow terms):

| Triage result | When |
|---|---|
| **Resolve before target-state design** | T1 is Yes or Unclear **and** T2 is No. |
| **Resolve before dependent decision** | T2 is Yes, but T1 is Yes or Unclear: option analysis may proceed, and the named target-state decisions cannot be finalized until it is resolved. |
| **May continue into a later activity** | T1 is No and T2 is Yes, and the applicable client material allows the item to remain open into that kind of activity (for example target-state design detail, control assessment, UX, engineering). Name the activity. |

For each gap also record: its possible impact if it stays open; the next investigation, source or role **where the evidence establishes one**; otherwise "Not established". Never assign an owner, role or activity to make the table look complete.

## 2. Readiness questions

Answer each with *Sufficient / Partly / Insufficient*, the evidence, and the gaps involved:

1. Is the relevant current landscape sufficiently understood?
2. Are major current responsibilities and authority boundaries known?
3. Are material interfaces and data flows sufficiently understood?
4. Do unresolved gaps remain that could force a fundamentally different architecture?

## 3. Readiness outcomes

| Outcome | Use when |
|---|---|
| **Ready for target-state option analysis** | Questions 1–3 are Sufficient, and every gap is *May continue into a later activity*. The evidence supports exploring options without inventing fundamental current-state behaviour. |
| **Ready with material evidence gaps** | No gap is *Resolve before target-state design*, and no question is Insufficient, but at least one gap is *Resolve before dependent decision* or a question is Partly. Name those gaps and the decisions they hold open. |
| **Not ready for target-state design** | Any gap is *Resolve before target-state design*, or any of questions 1–3 is Insufficient. |

Never give a readiness outcome because the artifacts are structurally complete. If triage ran without applicable client standards, say so in the outcome line.

## 4. Evidence questions and pause

Only when the outcome is *Not ready for target-state design*:

- Raise the **minimum** focused questions needed to clear the *Resolve before target-state design* gaps. One question per gap where possible. No technical questionnaire.
- For each, state the authoritative source or role needed, from the evidence and client role guidance. Name a person only where client evidence makes them responsible for that system or matter; otherwise name the role, or "Not established".
- Persist the questions (`EQ-nn`) in the readiness file **before** presenting them. Do not answer them through domain inference.
- Then pause as described in SKILL.md.

When the outcome is not *Not ready*, raise no questions. Recommended evidence-gathering actions for remaining gaps go in the readiness file as recommendations only.

## 5. Consistency checks

Run before writing. Fix defects in owned artifacts. Record results in the readiness file as **Pass** or **Defect fixed** (workflow terms).

| # | Check |
|---|---|
| 1 | Every `[Fact]` and `[Constraint]` cites a registered authoritative source within its recorded scope; no fact rests on a requirement, delivery output or recorder's note. |
| 2 | Every client gap ID in the evidence appears in the gap register, unchanged; every workflow gap uses `CSG-nnn` and is labelled *Workflow*. |
| 3 | Every gap in the register is triaged in the readiness file, and every gap referenced anywhere exists in the register. |
| 4 | Every component and interface has an impact classification with its basis; no *Potential* has been promoted without evidence. |
| 5 | Every diagram node and edge maps to an inventory key; every in-scope inventory entry with an established relationship appears; gap-affected elements are marked as uncertain. |
| 6 | No artifact proposes a target architecture, new component, API, technology, integration pattern or decision, or a future interaction. Matters needing one carry only `[Target-state decision required]`. |
| 7 | No requirement is restated more strongly, narrowly or broadly than the accepted package. |
| 8 | No person, owner, role assignment, resolution activity or date appears without client evidence. |
| 9 | Every assumption has its four fields and does not stand in for a gap. |
| 10 | The readiness outcome follows from the triage and readiness questions, not from artifact completeness. |
