---
name: current-state-impact
description: Assess the current technical state and the impact of one change request from authoritative client evidence in this repository, before target-state solution design begins. Produces working current-state artifacts (assessment with requirements-to-impact mapping, component and interface inventories, Mermaid current-state context and flow diagrams, and a readiness view for target-state design) under delivery/<CR-id>/current-state/. An intermediate architecture-working capability, not a client lifecycle stage or client artifact. Proposes no target state. Run with /current-state-impact <CR-id>.
argument-hint: "<CR-id>"
disable-model-invocation: true
---

# Current-State & Impact Assessment

Establish, from authoritative evidence, what exists today and where one change request touches it, so target-state solution design can start without inventing current-state facts. Produce the six [owned artifacts](#owned-artifacts), keep evidence gaps visible, give a readiness outcome for target-state design, and stop.

This is an **intermediate architecture-working capability** of this delivery workflow. It is not a client-defined lifecycle stage, and its outputs are not client-mandated artifacts, not the Solution Design, and not architecture approval. Say so in every owned artifact.

This skill holds **no client rules**. Evidence rules, readiness expectations, roles, authority and terminology come from the client material in `enterprise-inputs/`, read fresh on each run. Do not rely on memory, on this skill's files, on other changes' outputs, or on earlier summaries of client material.

## Responsibility boundary

The **main agent** coordinates the user, records confirmed or authorized client inputs under `enterprise-inputs/`, obtains additional technical evidence, decides when to invoke this skill, and coordinates later capabilities such as target-state solution design.

**This skill** analyzes repository evidence, writes only its owned artifacts, identifies evidence gaps and judges whether current state is understood well enough to begin target-state design.

## Ground rules

- **`enterprise-inputs/` is read-only.** Never create, modify, supersede or delete anything under it, whatever the evidence or authorization.
- **Repository inputs only.** Client evidence comes only from `enterprise-inputs/`. Conversation content, delivery outputs (requirements, review reports, intake outputs, this skill's own artifacts) and external systems (Jira, Confluence, SharePoint, code repositories, APIs) are not client evidence. Evidence that exists only elsewhere must first be recorded in the change folder by the main agent.
- **Classify every statement** as defined in [classification.md](classification.md). A current-state fact cites authoritative evidence within that source's recorded scope and authority. Domain knowledge may prompt a gap or question; it never becomes a fact, an impact or an assumption that closes a gap.
- **Current state only.** Do not propose a target architecture; choose components, services, APIs, technologies or integration patterns; make architecture decisions; draw target-state diagrams; begin control assessment; or write the Solution Design. Where a matter needs a target-state decision, say only that it does: `[Target-state decision required]`.
- **Requirements are authoritative for business intent.** Never modify, reinterpret, strengthen or narrow them. A conflict between a requirement and current-state evidence is recorded as a gap and reported, not resolved.
- **Unknowns stay visible.** Never resolve a gap by plausible technical inference. A gap closes only when authoritative evidence in the repository resolves it.
- **Invent nothing.** No client identifiers, people, names, role assignments, owners, dates, resolution activities or answers. Name a person only as client evidence names them, and only in the capacity it states. Workflow keys are labelled as workflow keys.
- **Supersede, don't erase.** Changed content stays in the artifact's History, quoted and marked superseded with date and cause.
- **Stay in scope.** Do not begin another delivery activity or invoke agents. You may recommend a next activity.
- **Follow the repository conventions** in `CLAUDE.md`, read at the start of each run.

## Runtime input

The first token of `$ARGUMENTS` is one change ID whose folder `enterprise-inputs/changes/<CR-id>/` exists. Never choose a change yourself. Any remaining text is the user's instruction for this run (for example, a request for a fresh pass).

## Owned artifacts

All under `delivery/<CR-id>/current-state/`. This skill writes nothing else. Links inside them are relative from that folder.

| File | Role | Contract |
|---|---|---|
| `current-state-assessment.md` | Main narrative: sources, business context, current-state summary, requirements-to-impact mapping, constraints, assumptions, gap register, conclusions, items not to assume | [formats/current-state-assessment.md](formats/current-state-assessment.md) |
| `current-state-components.md` | Component inventory with impact classification | [formats/current-state-components.md](formats/current-state-components.md) |
| `current-state-interfaces.md` | Interface inventory with impact classification | [formats/current-state-interfaces.md](formats/current-state-interfaces.md) |
| `current-state-context-diagram.md` | Mermaid current-state context diagram | [formats/diagrams.md](formats/diagrams.md) |
| `current-state-flow-diagram.md` | Mermaid current-state runtime/servicing and data-flow view | [formats/diagrams.md](formats/diagrams.md) |
| `current-state-readiness.md` | Gap triage, readiness outcome, any evidence questions | [formats/current-state-readiness.md](formats/current-state-readiness.md) |

How they interact: the **inventories** are the single home of component (`CMP-nn`) and interface (`IF-nn`) entries and their impact classifications. The **assessment** owns the source register (`SRC-nn`), constraints, assumptions, the requirements-to-impact mapping and the **gap register**, and references inventory keys rather than repeating entries. The **diagrams** draw only inventory keys and annotate gaps by their register IDs. The **readiness** file triages every gap in the register and holds the outcome and any evidence questions. A client fact's home is always the cited `enterprise-inputs/` file, never an owned artifact.

## Hard stops: stop and create nothing

Stop without creating or changing any artifact, and tell the user exactly which repository input is missing, when:

1. **No change ID was given.** List the folders under `enterprise-inputs/changes/` and ask which to use.
2. `enterprise-inputs/changes/<CR-id>/` does not exist.
3. **Accepted requirements are unavailable**: no requirements package (feature and stories) exists under `delivery/<CR-id>/requirements/`; no business acceptance of it is recorded in the change folder by the role the applicable client material gives that authority; the acceptance does not cover the package's current content; or client evidence states that solution-assessment entry is not satisfied. Name the condition and the evidence found.
4. **No authoritative current-state technical evidence** exists in the change folder (see [classification.md §2](classification.md#2-source-authority)). Business requirements, discovery answers about business behaviour and delivery outputs do not count.
5. **Non-conforming current-state artifacts exist.** Any file in `delivery/<CR-id>/current-state/` does not follow its contract, the folder holds other files, or only some of the six owned artifacts exist. Leave everything unchanged, explain the mismatch, state that migration is outside this skill, and ask the user how to proceed.

## Workflow

### 1. Check prerequisites and mode

Read `CLAUDE.md`. Apply the hard stops. **New**: no owned artifacts exist; run steps 2–9. **Resume**: all six exist and conform; go to [Resume](#resume).

### 2. Locate and check the governing material

- List every file in `enterprise-inputs/templates/`, `standards/` and `guidance/`. Do not assume file names.
- Read each enough to know its purpose and applicability statement. Select the material governing: current-state evidence and authority; assumptions and unknowns; solution readiness and open items; solution-assessment entry; participant roles and authority; what the Solution Design expects of current-state context and impact inventories; open-item handling and information history.
- Check applicability against the change's recorded classification **and** solution assessment as the activity. Change-specific client statements applying a document count as applicability evidence. Record material not applied, with the reason.
- If no applicable evidence or readiness material can be established, record a workflow gap (`CSG-nnn`, type *Governing material*), continue the analysis, and state in the readiness outcome that triage used only this skill's workflow tests.
- Apply the documents as read. Do not copy them into the artifacts beyond short quotations needed to cite them.

### 3. Confirm the business baseline

- Read the accepted feature and stories, the client acceptance record, and the requirements readiness assessment for its declared state and open items.
- Read the latest independent requirements-review report outcome and the review-findings tracker, where they exist, for deferred or open items that bear on current state (for example items deferred into system or dependency analysis). They are delivery context, not client evidence.
- Record the business baseline in the assessment by requirement key and link. Do not restate or reinterpret requirements.

### 4. Discover and register the evidence

- Read every file in the change folder. Respect superseded markers: current positions govern.
- Register each source used in the source register with its provider role, type, and the authority and scope **as the source records them** ([classification.md §2](classification.md#2-source-authority)). Annotations marked as not part of the client evidence (for example recorder's notes) are registered as context, never as facts.
- Capture client-provided gap IDs exactly as given. Note conflicts between sources as workflow gaps; do not choose between them.

### 5. Build the inventories

Create a component entry for each application, service or component that the evidence names as relevant, and an interface entry for each current interaction it establishes. Populate each field from evidence; otherwise write "Not established" and link a gap. Classify impact per [classification.md §3](classification.md#3-impact-classification).

### 6. Write the assessment

Follow its contract. Build the requirements-to-impact mapping ([classification.md §4](classification.md#4-requirements-to-impact-mapping)) for each material requirement or required behaviour. Record constraints, any genuinely necessary assumptions, the gap register, conclusions and items target-state design must not assume.

### 7. Draw the diagrams

From the inventories only, per [formats/diagrams.md](formats/diagrams.md). No element may appear in a diagram that is not in an inventory or the evidence; no future interaction may appear at all.

### 8. Triage gaps and assess readiness

Per [readiness.md](readiness.md). Triage every gap in the register against the applicable readiness and design standards, answer the readiness questions, and derive the outcome. If any gap genuinely prevents target-state design, write the minimum evidence questions into the readiness file before presenting them.

### 9. Check, write and report

- Run the [consistency checks](readiness.md#5-consistency-checks) and fix defects in owned artifacts before writing.
- Write all six artifacts, each with `Last updated` and a History entry for this pass.
- Report: readiness outcome; components and interfaces by impact classification; gaps by triage result (client IDs preserved, workflow gaps labelled); items target-state design must not assume; any evidence questions with the source or role needed; ambiguities in the evidence or governing material.
- Then: if the outcome is *Not ready for target-state design*, [pause](#pause). Otherwise stop. Do not begin target-state design; the user decides what happens next.

## Pause

- The owned artifacts show the current state; the readiness file holds the open evidence questions. A fresh session resumes from the repository alone.
- Tell the main agent: the question IDs; the authoritative source or role needed for each, where established; that responses must be recorded under `enterprise-inputs/changes/<CR-id>/` outside this skill, with provider, role and date; and that the next step is `/current-state-impact <CR-id>` again.
- Stop. Do not answer the questions or assume answers.

## Resume

1. **Reload.** Read the six artifacts, `CLAUDE.md`, the governing material and the change folder. Re-check applicability if governing material changed. Re-check the business baseline if the requirements package or its acceptance changed; if acceptance no longer covers the current content, apply hard stop 3 without changing artifacts.
2. **Detect new evidence** in the change folder since the artifacts' last update.
3. **Match and verify.** Match each piece to the gap or question it addresses. Accept it only if it shows who provided it, in what role, and that the role is authoritative for that matter. Otherwise keep the gap open and record why.
4. **Update only what is affected**: entries, mapping rows, constraints, diagrams, triage and outcome. A resolved gap stays in the register marked Resolved with its resolving source and date. Move superseded content to History.
5. **New gaps only where evidence creates them.**
6. **Check, write and report** as in step 9.
