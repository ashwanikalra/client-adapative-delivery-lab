# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

A hands-on lab for designing and evolving client-specific, AI-assisted SDLC delivery workflows. It holds Markdown delivery artifacts and one small deterministic consistency checker (`tools/check-consistency.py`, configured by `config/delivery-workflow.yaml`). There is no application code or build.

## Where information lives

- `enterprise-inputs/` holds client-provided source material only.
  - `templates/`, `standards/` and `guidance/` are reusable across changes. They must not contain anything specific to one change request.
  - `changes/<CR-id>/` holds client-provided information for a single change request.
- `delivery/<CR-id>/` holds delivery outputs we produce for a change request. Outputs cite their `enterprise-inputs/` sources with relative links, so a reader can tell client evidence from our analysis.
  - `delivery/<CR-id>/baselines/` holds checker baseline metadata (workflow records, not client artifacts).

## Information authority

- The client is the authority for everything in `enterprise-inputs/`. Change it only to record new client-provided information or with client authorization. Never add rules the client did not supply.
- When client input mixes reusable practice with change-specific detail, put the reusable part in the reusable folders and the rest under `changes/<CR-id>/`.
- When information is superseded, mark it as superseded. Do not silently delete it, and do not leave it looking current.
- Credit client inputs to the role that provided them.

## Working conventions

- Keep changes proportional to the task being performed.
- Do not begin a new delivery activity without user direction. You may identify or recommend an appropriate next activity when relevant.
- When available evidence does not support a material decision, surface the ambiguity rather than resolving it through unsupported inference.
- Do not infer or invent people, names, or role assignments.
- Read and apply the authoritative client templates, standards and guidance relevant to the work, including their applicability boundaries, rather than relying on summaries of them.

## Cross-artifact consistency

Run `python tools/check-consistency.py check --cr <CR-id> --format json` before progressing to a downstream delivery activity, after material changes to accepted requirements or current-state artifacts, and when the user asks for consistency validation. Then:

1. Read the structured results and report STALE, UNBASELINED and error results with their evidence.
2. Name the capability in each result's `follow_up` as the recommended next step.
3. Get the user's authorization before rerunning a capability or running `record-baseline`. Never edit or regenerate artifacts, or record a baseline, just to clear a result. Use `--basis refreshed` only after the capability has refreshed the family.

The checker is deterministic only. A PASS is not evidence of semantic correctness or continued business acceptance, and it does not track `enterprise-inputs/`, so new client evidence still has to be found by the skills.
