# CR-2026-0147: Client Clarifications

Change-specific positions provided by the client. The reusable standards and guidance they apply are in `enterprise-inputs/standards/` and `enterprise-inputs/guidance/`.

## Initial classification rationale

The client's intake assessment classified CR-2026-0147 as a Moderate digital-channel enhancement because it changes an existing authenticated customer-facing banking capability and is expected to require technology and control assessment, while nothing currently known indicates a major transformation.

## Readiness position (Client Delivery Lead)

**Current position:** The accountable business/product owner has been confirmed (see [owner-confirmation.md](owner-confirmation.md)). This closes the outstanding intake entry condition, and CR-2026-0147 can now begin requirements elaboration.

*Superseded:* The Client Delivery Lead earlier treated CR-2026-0147 as ready without condition, and then as "ready for requirements elaboration, subject to confirmation of the accountable business/product owner before elaboration begins." The current position above replaces both.

## Handling of open items

- Confirmation of the accountable business/product owner is an entry condition and must be resolved before requirements elaboration begins. **Resolved:** Maya Shah has been confirmed.
- Eligibility, supported replacement scenarios, customer journey, exception handling and servicing behaviour appropriately begin to be explored during requirements elaboration.
- Impacted systems, technical dependencies and control implications may only become fully understood during solution or control assessment and should not be forced to closure during requirements elaboration.

*Superseded:* Earlier wording said that open questions such as eligibility and supported replacement scenarios were "expected to be resolved during elaboration." The points above replace it.

## Requirements elaboration

These apply the reusable [Requirements Readiness Standard](../../standards/requirements-readiness-standard.md), [Requirements Quality Guidance](../../guidance/requirements-quality-guidance.md) and [Requirements Discovery Guidance](../../guidance/requirements-discovery-guidance.md) to this change, which is classified as a Moderate digital-channel enhancement:

- The feature must trace to CR-2026-0147. Traceability runs CR-2026-0147 → Feature → Story → Acceptance Criteria.
- Maya Shah, as accountable business owner for CR-2026-0147, must accept that the elaborated requirements represent the intended business capability sufficiently for solution assessment to begin. Role assignments are in [discovery-participants.md](discovery-participants.md).

### Starting points for discovery

Eligibility, supported replacement scenarios, customer journey, exception handling and detailed servicing behaviour provide legitimate starting areas for CR-2026-0147. Additional questions are expected to emerge from the answers, in line with the progressive-discovery principle in the Requirements Discovery Guidance.

## Round 1 process clarifications

Provided by the Client Delivery Lead on 2026-11-30, with the round-1 discovery responses ([discovery-responses-round-1.md](discovery-responses-round-1.md)). They are recorded here as positions for CR-2026-0147. The client has not stated whether they also apply to other changes.

### Audience for the working Requirements Readiness Assessment

- the accountable business/product owner;
- the Business Analyst;
- the Delivery Lead;
- relevant requirements contributors, as needed;
- the architect/technology lead may also use it as solution assessment approaches.

### Business rationale for the intake record

- Maya Shah has authority to provide and confirm the missing intake Business rationale.
- Elena Park (Business Analyst) may document it, but Maya Shah must confirm it before the intake record is corrected.
- **Resolved 2026-11-30:** Maya Shah confirmed and approved the rationale, and it has been added to the intake record ([discovery-responses-round-2.md](discovery-responses-round-2.md), RD-05).
- *Superseded:* "**Open:** The rationale has not yet been supplied, so the intake record has not been corrected."

### Control participants

- Daniel Mercer (Delivery Lead) coordinates the identification of appropriate control participants when needed.
- The relevant control functions determine their own applicability, assessment and approval responsibilities.
- No specific control participant is to be added to the requirements discovery group yet.

## Round 2 readiness interpretation

Provided by the Client Delivery Lead on 2026-11-30, with the round-2 discovery responses ([discovery-responses-round-2.md](discovery-responses-round-2.md)). The client confirms:

- RD-13 does not need every UX/message/channel detail closed before Ready for business review, because the required business outcome is now established.
- RD-14 is a non-blocking upstream-artifact maintenance action. It must be completed but does not determine requirements readiness.
- More generally, requirements readiness depends on whether the necessary business understanding and decisions exist, not whether every associated documentation-maintenance action has already been executed.

*Scope of the general statement:* It is recorded here, as received with CR-2026-0147's responses. The client has not stated whether it is reusable guidance for other changes. It has therefore not been added to `enterprise-inputs/standards/` or `guidance/`.

## Round 3 readiness interpretation

Provided by the Client Delivery Lead on 2026-11-30, with the round-3 discovery responses ([discovery-responses-round-3.md](discovery-responses-round-3.md)). The Client Delivery Lead confirms:

- RD-13 is sufficiently resolved for requirements readiness. Exact wording, UX presentation, assisted channels and applicable control-specific guidance may remain for later activities.
- RD-16 is a non-blocking upstream-artifact maintenance action. It must be completed and tracked but does not determine requirements readiness.
- Requirements readiness depends on whether the necessary business understanding and decisions exist, not whether every associated documentation-maintenance action has already been executed.

*Scope of the general statement:* As in round 2, it is recorded for CR-2026-0147 only. The client has not stated that it is reusable guidance for other changes.

## Round 4 readiness position

Provided by the Client Delivery Lead with the round-4 discovery responses ([discovery-responses-round-4.md](discovery-responses-round-4.md)), recorded 2026-12-01. The Client Delivery Lead confirms:

- RD-18 is sufficiently resolved for requirements readiness.
- RD-19 is non-blocking. The Requirements Readiness Standard does not require named specialists for every later-stage activity before business review. For outstanding items, the client expects that the item is clearly described, the appropriate subsequent activity is identified, accountability for coordinating resolution is established, and no unresolved business decision prevents meaningful solution assessment.
- **Overall position:** CR-2026-0147 has sufficient established business requirements to proceed to independent requirements review. This does not constitute final business acceptance.

*Scope of the general statements:* As in rounds 2 and 3, they are recorded for CR-2026-0147 only. The client has not stated that they are reusable guidance for other changes.
