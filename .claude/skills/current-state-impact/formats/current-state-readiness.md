# Contract: `delivery/<CR-id>/current-state/current-state-readiness.md`

A concise working view of whether target-state design can begin. Triage, questions, outcomes and checks follow [../readiness.md](../readiness.md). Links are relative from `delivery/<CR-id>/current-state/`.

A file conforms only if it has the header fields and numbered sections below, in this order.

## Structure

```markdown
# Current-State Readiness for Target-State Design (Working): <CR-id>

> Workflow readiness view by the current-state-impact workflow. It is not client architecture
> approval, not a client readiness decision, and not an independent review.

**Readiness outcome:** <outcome> <caveat if triage ran without applicable client standards>
**Workflow status:** Complete: stopping for user direction | Paused: awaiting current-state evidence (EQ-nn, …)
**Last updated:** <YYYY-MM-DD>

<workflow terminology statement, stating that the outcome terms are workflow terms, not client policy>

## 1. Basis
Applicable client design and readiness material used for triage (links), and how it was applied.

## 2. Readiness questions
| # | Question | Answer | Evidence and gaps |

## 3. Gap triage
| Gap ID | Origin | T1 Architecture-shaping | T2 Safe option analysis | Triage result | Possible impact if open | Next investigation / source / activity |
"Not established" where the evidence establishes no next step.

## 4. Before target-state design
Gaps triaged *Resolve before target-state design*, or "None".

## 5. Open into target-state design and later activities
### 5.1 Resolve before dependent decision
Each gap and the target-state decisions it holds open.
### 5.2 May continue into a later activity
Each gap and the activity named.

## 6. Recommended evidence gathering and questions
Recommended actions, with the source or activity where established.
When Not ready only:
| EQ | Gap | Question | Authoritative source / role needed | Status (Open / Answered <SRC, date>) |

## 7. Consistency checks
| # | Check | Result |

## 8. History
Dated outcome and status changes; superseded positions quoted and marked superseded with cause.
```
