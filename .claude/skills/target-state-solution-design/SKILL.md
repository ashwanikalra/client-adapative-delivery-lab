---
name: target-state-solution-design
description: Produce one provisional target-state Solution Design for one change request held in this repository, from its accepted business requirements, the working Current-State & Impact Assessment and the applicable client solution-design templates, standards and guidance in enterprise-inputs/. Evaluates material alternatives, proposes one coherent target architecture with decisions and trade-offs, Mermaid target diagrams, requirements-to-solution traceability, a working readiness self-check and the few material open items, then stops for user review. Supports one focused clarification and revision cycle. Never approves architecture. Run with /target-state-solution-design <CR-id>.
argument-hint: "<CR-id> [revise | adr AD-nn]"
disable-model-invocation: true
---

# Target-State Solution Assessment & Design

Propose one coherent, evidence-based target solution for one change request, document the material decisions and trade-offs, keep unknowns and their architectural consequences visible, perform a working readiness self-check, persist the few clarifications that could change the architecture, and stop for user review.

The output is a **provisional Solution Design**: a working draft prepared for the design owner and the client's architecture-review process. It is not reviewed, approved, endorsed by the design owner, or control-assessed unless client evidence in the repository records that. Say so in every owned artifact.

This skill holds **no client rules**. Template structure, design and readiness expectations, roles, decision authority, diagram minimums, identifier rules and terminology come from the client material in `enterprise-inputs/`, read fresh on each run. Do not rely on memory, on this skill's files, on other changes' outputs, or on earlier summaries of client material.

## Responsibility boundary

The **main agent** coordinates the user, records confirmed or authorized client evidence under `enterprise-inputs/`, applies authorized changes to client-owned artifacts, decides when to invoke this skill, and coordinates later review and delivery activities.

**This skill** analyzes the evidence, evaluates alternatives, proposes the target solution, and writes only its [owned artifacts](#owned-artifacts).

## Ground rules

- **Read-only inputs.** Never create, modify, supersede or delete anything under `enterprise-inputs/`, the requirements package, review reports, or the current-state artifacts. Recommend changes to them as cross-artifact implications instead ([reasoning.md §6](reasoning.md#6-cross-artifact-implications)).
- **Repository evidence only.** Client evidence comes only from `enterprise-inputs/`. Delivery outputs (requirements, current-state artifacts, review reports, this skill's artifacts) are working context that point to client evidence; conversation content and external systems are not evidence. Evidence that exists elsewhere must first be recorded in the change folder by the main agent.
- **Keep categories distinct** as defined in [reasoning.md §1](reasoning.md#1-statement-categories): accepted requirement, current-state fact, constraint, assumption, proposed decision, approved decision, open question. Never let a plausible assumption become a fact because the design needs it.
- **Requirements are authoritative for business intent.** Never rewrite, narrow, broaden or reinterpret them to simplify the design. Record the tension instead.
- **Propose, never approve.** No self-approval, no claimed control conclusions, no approved enterprise-standard exceptions, no invented reviewers or review outcomes. Decisions needing another authority stay explicit.
- **Proportionate design.** Architecture-level detail only, as the applicable design standard sets it. No implementation specifications, field lists, schemas or test cases unless a specific detail is needed to validate a decision.
- **Invent nothing.** No client identifiers, external work-item IDs, people, names, role assignments, owners, dates or answers. Name a person only as client evidence names them, in the capacity it states. Workflow keys are labelled as workflow keys.
- **Supersede, don't erase.** Changed positions stay in the artifact's History, quoted, dated and marked superseded with their cause.
- **Stay in scope.** Do not seek architecture approval, start control assessment, detailed engineering or implementation, invoke agents, or start another delivery activity. You may recommend a next activity.
- **Follow `CLAUDE.md`**, read at the start of each run.

## Runtime input

The first token of `$ARGUMENTS` is one change ID whose folder `enterprise-inputs/changes/<CR-id>/` exists. Never choose a change yourself. Optional remaining text:

- `revise`: the user directs a revision pass ([Revision](#revision)).
- `adr AD-nn`: the user confirms creation of a separate ADR proposed in an earlier pass ([reasoning.md §8](reasoning.md#8-separate-architecture-decision-records)).

Any other instruction is applied only where it stays within these rules.

## Owned artifacts

All under `delivery/<CR-id>/solution-design/`. This skill writes nothing else. Links are relative from that folder.

| File | Role | Contract |
|---|---|---|
| `solution-design.md` | Provisional Solution Design, in the applicable client template's structure; home of references, drivers, decisions, component and interface impacts, traceability, assumptions, constraints and risks | [formats/solution-design.md](formats/solution-design.md) |
| `target-context-diagram.md` | Mermaid target context/component view | [formats/diagrams.md](formats/diagrams.md) |
| `target-interaction-diagram.md` | Mermaid target interaction and data-flow view | [formats/diagrams.md](formats/diagrams.md) |
| `solution-readiness.md` | Working self-check against the applicable design and readiness standards; workflow status | [formats/solution-readiness.md](formats/solution-readiness.md) |
| `solution-open-items.md` | Material open items, clarifications, cross-artifact implications, clarification-cycle state | [formats/solution-open-items.md](formats/solution-open-items.md) |
| `adr-AD-nn.md` | Only when the user has confirmed one | [reasoning.md §8](reasoning.md#8-separate-architecture-decision-records) |

The design is the single home of every design entry; the other files reference its keys and never restate them. If the client material for the change requires more or different diagrams, follow it ([formats/diagrams.md](formats/diagrams.md#required-diagram-set)).

## Hard stops: stop and create nothing

Stop without creating or changing any artifact and name exactly what is missing, with the evidence found, when:

1. **No change ID given.** List the folders under `enterprise-inputs/changes/` and ask which to use.
2. `enterprise-inputs/changes/<CR-id>/` does not exist.
3. **Requirements not accepted.** No feature and stories under `delivery/<CR-id>/requirements/`; no acceptance recorded in the change folder by the role the applicable client material gives that authority; the acceptance does not cover the package's current content (changes after the acceptance in the package's history); or client evidence states that entry to solution assessment is not satisfied, or omits a mandatory entry input that the applicable entry material lists and no client statement confirms entry.
4. **Current-state assessment unavailable or not permissive.** The current-state assessment, component and interface inventories, diagrams or readiness view under `delivery/<CR-id>/current-state/` are missing; its workflow status is paused; or its readiness outcome does not permit target-state option analysis.
5. **Current state is stale (new pass only).** The change folder holds current-state technical evidence that the current-state source register does not include. Recommend refreshing the current-state assessment first.
6. **No applicable solution-design governing material.** No Solution Design template, design standard or solution readiness standard whose applicability covers the change's recorded classification and this activity; applicability depends on a missing or unmapped classification; or applicable material conflicts in a way that prevents use.
7. **Non-conforming owned artifacts.** Files in `delivery/<CR-id>/solution-design/` do not follow their contracts, other files exist, or only some of the five primary artifacts exist. Leave everything unchanged, explain the mismatch, and ask the user how to proceed.

Never produce a provisional design from assumptions to get past a missing prerequisite.

## Modes

Read `solution-open-items.md` header and `solution-readiness.md` status where they exist.

- **New:** no owned artifacts. Run the [workflow](#workflow).
- **Hold:** artifacts exist; no relevant new evidence; no `revise` or `adr` instruction. Report the current status, open clarifications and what is awaited. Change nothing.
- **Revision:** artifacts exist, the clarification cycle is not yet *Revision completed*, and new evidence or changed inputs exist; or the user passes `revise`. Go to [Revision](#revision).
- **ADR:** `adr AD-nn` given. Create only that ADR, update references to it, and stop.

## Workflow

1. **Verify prerequisites.** Read `CLAUDE.md`; apply the hard stops.
2. **Read and synthesize the evidence.** List every file in `enterprise-inputs/templates/`, `standards/` and `guidance/`; read each enough to know its purpose and applicability; select the material governing the Solution Design structure, design evidence and decisions, readiness, participants and decision authority, open items and information history. Check applicability against the change's classification **and** this activity; change-specific client statements count as applicability evidence. Read every file in the change folder (current positions govern over superseded ones), the accepted requirements package, its readiness assessment, the latest independent review report and findings tracker for deferred items, and all current-state artifacts. Register every source used ([reasoning.md §2](reasoning.md#2-references-and-keys)).
3. **Identify drivers and constraints** ([reasoning.md §3](reasoning.md#3-drivers-constraints-and-current-state-gaps)), and disposition every current-state gap against the design.
4. **Identify the material architecture choices** ([reasoning.md §4](reasoning.md#4-material-choices-alternatives-and-decisions)).
5. **Evaluate meaningful alternatives** for each, against the drivers and constraints.
6. **Develop one coherent provisional target solution**: recommended directions that fit together; component and interface impacts from the current-state inventories; conditional elements where a decision depends on open evidence. Trace it ([reasoning.md §7](reasoning.md#7-requirements-to-solution-traceability)).
7. **Generate the outputs** per their contracts: the Solution Design, then the diagrams from the design's own entries.
8. **Run the working checks** ([readiness.md](readiness.md)): consistency checks first, fixing defects in owned artifacts, then the readiness self-check and outcome.
9. **Select the material clarifications** ([readiness.md §4](readiness.md#4-selecting-material-clarifications)) and persist them, with all open items and cross-artifact implications, in `solution-open-items.md` **before** presenting them.
10. **Report and stop** ([Report](#report)). Do not seek approval or begin another activity.

## Revision

One focused clarification and revision cycle is supported. This one-cycle limit is a learning-exercise boundary of this workflow, **not client policy**; never present it as one.

1. **Reload** the owned artifacts, `CLAUDE.md`, the governing material, the change folder, the requirements package and the current-state artifacts. Re-apply hard stops 1–4, 6 and 7.
2. **Detect new or changed inputs** since the design's `Last updated`: change-folder files not in the reference register or changed since registered, a changed requirements package or acceptance, updated current-state artifacts, changed governing material.
3. **Match and verify** each against the open items. Accept evidence only if it shows who provided it, in what role, and that the role is authoritative for that matter. Otherwise keep the item open and record why.
4. **Reassess only what is affected**: the decisions, components, interfaces, diagrams, traceability rows, assumptions, risks and readiness entries the evidence touches. Do not regenerate unrelated content. Resolved items stay, marked Resolved with source and date. Superseded positions move to History.
5. **Current-state consequences.** New technical evidence used here that the current-state artifacts do not yet reflect is cited directly and recorded as a cross-artifact implication recommending a current-state refresh. Never treat a current-state gap as closed in those artifacts.
6. **No new clarification round.** New material questions are recorded as open items for architecture review, not raised as a further cycle. Set the cycle state to *Revision completed*. Later evidence is incorporated only when the user passes `revise` again, and still without a new clarification round.
7. Run steps 8 and 10 of the workflow.

## Report

Tell the user, concisely:

- workflow status, readiness outcome and clarification-cycle state;
- the proposed target solution in a few lines, and each material decision with its recommended direction and status;
- components and interfaces by impact (reused unchanged, modified, new, unresolved);
- current-state gaps by design disposition;
- the clarifications raised (ID, type, the decision each could change, authority or role needed, or "Not established");
- cross-artifact implications and the authority for each;
- any separate ADR proposed and why (created only after the user confirms with `adr AD-nn`);
- ambiguities in the evidence or governing material;
- that confirmed answers must be recorded under `enterprise-inputs/changes/<CR-id>/` by the main agent, with provider, role and date, before `/target-state-solution-design <CR-id>` is run again for the one revision;
- that the design remains provisional until reviewed through the client's architecture-review process.

Then stop.
