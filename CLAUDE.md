# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

A hands-on lab for designing and evolving client-specific, AI-assisted SDLC delivery workflows. It holds Markdown delivery artifacts only. There is no application code, build, lint or test tooling.

## Where information lives

- `enterprise-inputs/` holds client-provided source material only.
  - `templates/`, `standards/` and `guidance/` are reusable across changes. They must not contain anything specific to one change request.
  - `changes/<CR-id>/` holds client-provided information for a single change request.
- `delivery/<CR-id>/` holds delivery outputs we produce for a change request. Outputs cite their `enterprise-inputs/` sources with relative links, so a reader can tell client evidence from our analysis.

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
