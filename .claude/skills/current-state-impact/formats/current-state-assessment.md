# Contract: `delivery/<CR-id>/current-state/current-state-assessment.md`

The main narrative assessment. Labels, keys and confidence follow [../classification.md](../classification.md). Links are relative from `delivery/<CR-id>/current-state/`.

A file conforms only if it has the header fields and numbered sections below, in this order.

## Structure

```markdown
# Current-State & Impact Assessment (Working): <CR-id>

> Working artifact of the current-state-impact workflow, an intermediate architecture-working
> capability. It is not a client lifecycle stage or client-mandated artifact, not the Solution
> Design, and not architecture approval. It describes the current state and proposes no target state.

**Request:** <title as recorded in client evidence>
**Classification:** <as recorded in client evidence>
**Accepted requirements:** <links to feature and stories> · acceptance <link, role, recorded date>
**Readiness outcome:** <outcome> (see [current-state-readiness.md](current-state-readiness.md))
**Last updated:** <YYYY-MM-DD>

All keys in this artifact set (SRC, CMP, IF, CON, ASM, RIM, CSG, EQ) are workflow keys, not client identifiers.

<workflow terminology statement>

## 1. Purpose and scope
What this assessment covers for this change, and what it does not (target-state design,
control assessment, Solution Design).

## 2. Source and evidence register
| Ref | Source (link) | Provided by (role) | Type | Authority and scope as recorded | Used for |
Types: Current-state technical evidence · Business servicing evidence · Accepted requirements ·
Client acceptance or positions · Governing material · Delivery context (not client evidence).
Then: governing material applied, with its applicability to this classification and activity;
material considered but not applied, with the reason; any annotations registered as context only.

## 3. Accepted business context
Only the business context needed for current-state analysis, by requirement key and link.
Deferred or open items from requirements and review that bear on current state, by ID.

## 4. Current-state summary
### 4.1 Landscape and responsibilities
### 4.2 Runtime and servicing flows
### 4.3 Interfaces and interaction styles
### 4.4 Significant data movement
### 4.5 Authentication and identity context
### 4.6 Operational behaviour
Each statement labelled. Reference inventory keys and diagrams rather than repeating entries.
State "Not established" with a gap reference where evidence is silent.

## 5. Requirements-to-impact mapping
| RIM | Requirement / behaviour | Current component / interface | Supporting evidence | Confirmed impact or impact hypothesis | Confidence | Gap |

## 6. Established constraints
| CON | Constraint (as stated) | Source | What the source says it does not decide, if stated |

## 7. Architectural assumptions
| ASM | Assumption | Why necessary | Impact if false | Validation source or activity |
Or: "None. No assumption was necessary; unknowns are recorded as gaps in §8."

## 8. Current-state evidence gaps
| Gap ID | Origin (Client / Workflow) | Gap (short; link to client wording where client-owned) | Affects (CMP / IF / RIM) | Status (Open / Resolved <date, SRC>) |
Triage is in the readiness file; do not duplicate it here.

## 9. Current-state conclusions
What is established, what is not, and where target-state assessment must focus. No target-state
recommendation.

## 10. Items target-state design must not assume
Each item, why it must not be assumed, and the gap or evidence behind it. Mark each matter that
needs a target-state decision `[Target-state decision required]`.

## 11. History
Dated entries for each pass: what changed, superseded content quoted and marked superseded, with cause.
```
