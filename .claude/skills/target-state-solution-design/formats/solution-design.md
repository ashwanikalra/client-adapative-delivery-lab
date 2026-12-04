# Contract: `delivery/<CR-id>/solution-design/solution-design.md`

The provisional Solution Design. Labels, keys and decision statuses follow [../reasoning.md](../reasoning.md). Links are relative from `delivery/<CR-id>/solution-design/`.

## Structure

The body follows the **applicable client Solution Design template, read at runtime**: its sections, in its order, with its numbering and titles, and its required, conditionally required and "not applicable" rules. This contract does not reproduce the template. If the template changes, follow the new template and record the change in History.

The workflow adds only a header before the first template section and a History section after the last:

```markdown
# Solution Design (Provisional): <CR-id> — <request title as recorded in client evidence>

> Provisional working draft prepared by the target-state-solution-design workflow for the design
> owner and the client's architecture-review process. Not reviewed, not approved, not endorsed by
> the design owner and not control-assessed unless section <review and approval> records client
> evidence of it. Proposed decisions are proposals.

**Classification:** <as recorded in client evidence>
**Governing template:** <link> (applicability: <basis>)
**Readiness (working):** <outcome> — see [solution-readiness.md](solution-readiness.md)
**Open items:** see [solution-open-items.md](solution-open-items.md) · clarification cycle: <state>
**Last updated:** <YYYY-MM-DD>

All keys (REF, DRV, SCON, SASM, AD, TCMP, TIF, TR, RSK, SOI, XA) are workflow keys, not client
identifiers. CMP, IF, CON, ASM, RIM and CSG keys are those of the current-state assessment.

<workflow terminology statement>

<template sections, in template order>

## History
Dated entries per pass: what changed and why; superseded content quoted and marked superseded.
```

A required template section that is genuinely not applicable states "Not applicable" and a brief reason. Template supporting outputs that may live inside the document (for example component, dependency or interface inventories, traceability, decision records) are placed in the section whose purpose covers them.

## Content by topic

Place each topic in the template section whose stated purpose covers it. If the template has no home for a topic that matters, put it in the nearest section and say so in History.

| Topic | Workflow content |
|---|---|
| Document control | Change reference; design owner as client evidence names the role and person, else "Not established"; version as a workflow draft number, labelled as such; status "Provisional — not reviewed"; review history and approvals only as client evidence records them, else "None recorded". |
| Summary | The change and the proposed approach in a few sentences a reviewer can grasp alone; the main open conditions. |
| Business context and objectives | By requirement key and link. No reinterpretation. |
| Scope and exclusions | Solution scope and exclusions as established; any material difference from accepted business scope, with an `XA`. |
| Requirements and traceability | `TR` table ([../reasoning.md §7](../reasoning.md#7-requirements-to-solution-traceability)). |
| Current-state context | A short summary of what matters for the design, citing client sources and current-state keys. Link the current-state artifacts; do not restate their inventories. |
| Proposed solution | Section-level statement that content is proposed unless labelled. `DRV` list. Target behaviour, end-to-end, and responsibilities of each major participating component. Conditional paths marked `[Conditional: SOI-nn]`. |
| Architecture diagrams | Link each diagram file with a short description of what it shows. The diagram files are the single source of the Mermaid. State the diagram set and its basis ([diagrams.md](diagrams.md#required-diagram-set)). |
| Component impacts | One table: key (`CMP`/`TCMP`), name as evidence gives it, impact (reused unchanged · modified · new · unresolved), proposed responsibility in the target, nature of change, responsible application or team as recorded, dependencies, governing `AD`, open items. Include the fields the template's component/dependency inventory requires. |
| Integration and interface impacts | One table: key (`IF`/`TIF`), source → target, purpose, impact (reused · enhanced · new · unresolved), interaction style (established, proposed, or open), significant behaviour, governing `AD`, open items. Not an interface specification. A new interface only where an `AD` justifies it. |
| Data | Significant data and its movement, systems of record, storage implications and sensitive data known now. No field lists. |
| Identity and access | Authentication, authorization and identity-context impacts, current facts and proposals separated. |
| Non-functional | Only NFRs established in requirements or client material, or architecture-relevant consequences of the design; unknown targets are open items, not invented numbers. |
| Security, privacy and control | Known considerations, applicability questions and items for specialist assessment, with the function as the client material names it. No control conclusions. |
| Operational and support | Logging, monitoring, support, failure and recovery behaviour known at design time; what is left to later operational design. |
| Dependencies | Systems, teams, services, initiatives and decisions the solution depends on, as evidence establishes them. |
| Assumptions and constraints | Two separate tables: constraints (`CON`/`SCON`, as stated, with what they do not decide) and assumptions (`SASM`, with their required fields). |
| Alternatives considered | Per `AD`: the options and their trade-offs ([../reasoning.md §4](../reasoning.md#4-material-choices-alternatives-and-decisions)). Not repeated in the decisions section. |
| Architecture decisions | Per `AD`: decision considered, recommended direction, rationale, dependencies and assumptions, unresolved conditions, status, authority, ADR candidacy. |
| Risks, issues and open questions | `RSK` table: risk or issue, impact, ownership where established, expected resolution activity. Open questions are referenced by `SOI` key and summarized in one line; their detail lives in the open-items file. Current-state gap dispositions ([../reasoning.md §3](../reasoning.md#3-drivers-constraints-and-current-state-gaps)) live here or in current-state context, once. |
| Delivery considerations | Sequencing, coexistence, migration or rollout matters visible at architecture level; not a plan. |
| Supporting references | The `REF` register ([../reasoning.md §2](../reasoning.md#2-references-and-keys)). |
| Review and approval | Review route and reviewer as the client material and change evidence state them; outcome "Not reviewed"; conditions and approval "None recorded" until client evidence records them. Never name a reviewer the evidence does not. |
