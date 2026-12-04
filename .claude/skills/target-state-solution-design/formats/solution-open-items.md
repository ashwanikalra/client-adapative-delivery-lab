# Contract: `delivery/<CR-id>/solution-design/solution-open-items.md`

Material unresolved architecture matters, clarifications, assumptions needing validation and cross-artifact implications. Selection and types follow [../readiness.md §4](../readiness.md#4-selecting-material-clarifications) and [../reasoning.md §5–6](../reasoning.md#5-business-behaviour-gaps). Links are relative from `delivery/<CR-id>/solution-design/`.

Keep it to material items. Routine detail for later engineering is summarized in one line per activity, not itemized.

A file conforms only if it has the header fields and numbered sections below, in this order.

```markdown
# Solution Open Items (Working): <CR-id>

> Working register of the target-state-solution-design workflow. Not client policy, not a decision
> log and not approval. Answers count only once recorded under enterprise-inputs/changes/<CR-id>/.

**Clarification cycle:** Not started | Clarifications raised <date> | Revision completed <date>
**Last updated:** <YYYY-MM-DD>

The single clarification and revision cycle is a learning-exercise limit of this workflow, not client policy.

<workflow terminology statement>

## 1. Clarifications raised
Items whose answer could materially change the architecture.
| SOI | Type (Technical evidence / Business decision / Control assessment / Architecture authority) | Question | Affects (AD, gap, requirement) | What changes by answer | Authority / role (person only where client evidence assigns) | Status (Open / Answered <REF, date> / Withdrawn <reason>) |

## 2. Other open items for architecture review
Material items carried into review without a clarification request (including those identified after
the cycle was used).
| SOI | Item | Affects | Why it can remain open now | Expected resolution activity or authority | Status |

## 3. Assumptions requiring validation
| SASM | Validation needed | Validating role or activity | Status |
References the design's SASM entries; does not restate them.

## 4. Cross-artifact implications
| XA | Affected artifact and location | Finding and evidence | Potential issue | Authority | Recommended action | Status |

## 5. Carried to later activities
One line per activity (for example detailed interface design, engineering, operational procedures,
control assessment), listing the gap or item IDs, as the client material allows.

## 6. History
Dated changes: items raised, answered, withdrawn or superseded, with cause.
```
