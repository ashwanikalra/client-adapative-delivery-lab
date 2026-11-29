# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

A hands-on lab for designing and evolving client-specific, AI-assisted SDLC delivery workflows. It currently has no application code, build, lint or test tooling. It holds Markdown delivery artifacts only. (The `.gitignore` is the stock Python template; no Python project exists yet.)

## Layout

- `enterprise-inputs/` holds artifacts that come from the (simulated) client enterprise and feed the delivery workflow.
  - `templates/change-request-template.md` is the client's **Change / Request Record Standard**. It defines the intake fields (Identification, Business Context, Scope, Delivery Context) and whether each one is required, required where known, or optional.
  - `standards/` holds the client's Intake Readiness Standard (10 criteria for entry into requirements elaboration) and its Initial Change Classification Model.
  - `guidance/intake-review-guidance.md` holds the client's rules for intake reviews. It defines four observation types (standards-based finding, artifact inconsistency, known unresolved item, domain observation), separates blocking issues from elaboration-stage issues, and says domain knowledge must be proportionate and never presented as established client fact.
  - `guidance/delivery-principles.md` holds the client's general delivery principles: correct upstream artifacts rather than patching downstream, resolve open items progressively across overlapping activities, and mark superseded guidance as superseded rather than deleting it silently or leaving it looking current.
  - Everything under `enterprise-inputs/` is client-provided source material. Do not edit it or add rules to it that the client did not supply.
  - `CR-2026-0147-intake.md` is a concrete change request at intake: debit-card replacement through authenticated digital banking, status "Accepted for requirements elaboration". It is the current working input for downstream stages such as requirements elaboration.

- `delivery/<CR-id>/` holds delivery artifacts produced for a change request, such as `intake-readiness-assessment.md`. There is deliberately no reusable review method or template yet. Add one only once repeated use shows it is needed.

## Working conventions from the client standard

These rules come from the change-request standard. Apply them to every artifact derived from enterprise inputs (requirements, analysis, designs, and so on):

- **Do not invent information to fill a field.** A mandatory field does not justify making up detail early. Statements like "none identified at intake" or "not yet determined" are valid answers.
- **Keep unknowns explicitly unknown.** Record material gaps as open items. Do not quietly turn them into assumptions. CR-2026-0147 lists its open items (eligibility, supported replacement scenarios, customer journey, exception handling, servicing behaviour); carry them forward and do not resolve them by guessing.
- **Describe business capability, not solution.** Titles and problem statements should not prescribe a technical solution.
- **Success indicators and impacted systems are optional at intake.** Do not invent measurable targets or a systems list.
- Keep within the stated scope and exclusions. For CR-2026-0147, new-card applications and credit-card replacement are out of scope.
