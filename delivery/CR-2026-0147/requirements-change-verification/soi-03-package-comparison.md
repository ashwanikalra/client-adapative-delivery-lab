# SOI-03 Refinement: Requirements Package Comparison

> Delivery analysis by the main agent (Claude Code), performed 2026-12-03 at the user's direction. It is not client evidence and not Elena Park's verification. It is not a business acceptance decision, and it is not an independent requirements review. Elena Park's verification is recorded separately in [soi-03-refinement-verification.md](../../../enterprise-inputs/changes/CR-2026-0147/soi-03-refinement-verification.md).

**Change:** CR-2026-0147
**Purpose:** Provide evidence for condition 2 of Maya Shah's conditional acceptance ([business-acceptance.md — Conditional acceptance of the SOI-03 requirements refinement](../../../enterprise-inputs/changes/CR-2026-0147/business-acceptance.md#conditional-acceptance-of-the-soi-03-requirements-refinement)): "No other business behaviour, scope or previously accepted requirement changes." Elena Park's verification states that she did not compare the complete package.
**Requirements artifacts:** not modified during this comparison.

## Baselines

| Baseline | Commit | Meaning |
|---|---|---|
| Accepted content | `822b801` | The package Maya Shah accepted on 2026-12-01. Her acceptance record identifies feature.md and user-stories.md as "unchanged in the repository since commit `822b801`". |
| Accepted state | `HEAD` (`cc9c032`) | The last committed version of the requirements artifacts, from commit `0c28ba1`, showing Accepted for solution assessment. The requirements folder is identical at `0c28ba1`, `4b8a3ab` and `cc9c032`. |
| Compared | Working tree, 2026-12-03 | The uncommitted SOI-03 refinement, before any further requirements-elaboration run |

## Method

1. Ran `git diff --stat` across `delivery/CR-2026-0147/requirements/` from each baseline to the working tree. Line-ending differences were ignored.
2. Read the full diff of feature.md and user-stories.md against `HEAD`.
3. Checked the `822b801` → `HEAD` diff of feature.md and user-stories.md, to confirm the accepted business content was intact at `HEAD`.
4. Filtered the `822b801` → working-tree diff for acceptance-criterion, FB, BR, FAC, story-statement and scope/out-of-scope lines.
5. For every removed line in the four changed files, checked whether its text survives in the new text, and classified each changed line.

## Results

### Files changed (working tree vs `HEAD`)

| File | Lines added / removed | Business content changed? |
|---|---|---|
| user-stories.md | +25 / −5 | Yes: F01-S01-AC16 and AC17 only (see below) |
| feature.md | +10 / −3 | No |
| requirements-discovery-log.md | +45 / −3 | No requirement content. Two new entries (RD-22, RD-23), two summary rows, and appended notes. |
| requirements-readiness-assessment.md | +37 / −17 | No requirement content. Assessment status, evidence and history only. |
| review-findings-tracker.md | 0 / 0 | Unchanged |

### Check 1: only the authorized SOI-03 refinement was introduced (Supported)

- Two requirement lines are new: F01-S01-AC16 and F01-S01-AC17. Their content matches the six outcomes and the "impression" statement in Maya Shah's SOI-03 decision ([solution-design-clarification.md — SOI-03](../../../enterprise-inputs/changes/CR-2026-0147/solution-design-clarification.md#soi-03-customer-outcome-after-partial-failure)).
- Two supporting additions in user-stories.md are non-normative. The first is a note that AC16 and AC17 make the partial-failure case explicit, and that AC4, AC13, AC14 and AC15 still apply. The second is a sentence in Error/exception behaviour referencing AC16 and AC17.
- No new story, scenario, journey step, business rule, required behaviour or acceptance condition was introduced.

### Check 2: no other accepted business behaviour or scope changed (Supported)

Between `822b801` and the working tree, the only acceptance-criterion, FB, BR, FAC, story-statement or scope lines that changed are the added AC16 and AC17. In particular, the following are textually unchanged:

- AC1, AC2, AC4, AC5 and AC7 to AC15, and the superseded markers for AC3 and AC6;
- FB-01 to FB-05, BR-01 to BR-05 and FAC-1 to FAC-3;
- the user story statement, the description, the scope and out-of-scope lists, dependencies and the unresolved acceptance areas.

The one changed line in the Error/exception behaviour section keeps its earlier text intact; a sentence was inserted into it.

### Check 3: other modifications are maturity, traceability, status and history only (Supported)

Every other changed line falls into one of these categories:

- **Maturity and status:** the feature and F01-S01 maturity lines and tables (Accepted for solution assessment → Ready for business review); the readiness assessment's workflow status, next maturity state and business-acceptance header; the business-acceptance criterion (Supported → Partly supported).
- **Traceability:** "Last updated" dates; feature Sources (two client files added); RD-22 and RD-23 entries and summary rows; AD-36 and AD-37; source row SDC; AC16 and AC17 in the §6 trace list; RD-22 and RD-23 links in open-item lines and criterion notes; an updated Business Analyst participant row.
- **History and notes:** dated History entries in feature.md, user-stories.md and the readiness assessment; appended update notes on RD-21 and on the round summary; updated working-check notes (checks 5, 7, 8, 10, 11) and a §6 consistency note; the §8 blocker row.

## Observations (not business changes)

1. **Abbreviated superseded quotes.** Several superseded maturity and status lines are quoted in shortened form with "…". Examples are the earlier maturity text in feature.md and user-stories.md, and the readiness assessment's earlier workflow-status and business-acceptance lines. The full earlier wording remains in Git at `HEAD`. This concerns history completeness, not business content.
2. **Status text now outdated.** The requirements artifacts still show Ready for business review, and show RD-23 as open with Elena Park's verification "not recorded". That was correct when written. It is now outdated because her verification has been recorded. Under this comparison's instruction, the artifacts were left unchanged. A requirements-elaboration run is needed to update them.
3. **Uncommitted baseline.** The compared refinement is uncommitted. Committing it would fix the verified version as a reference point. Any later changes to status text, from the next requirements-elaboration run, can then be compared against it.

## Conclusion

The comparison found no unexpected business change. The only business change from the accepted package is the authorized SOI-03 refinement (F01-S01-AC16 and AC17). All other modifications are maturity, traceability, status or history updates.

This comparison supports condition 2 as delivery evidence. It does not decide whether the conditional acceptance is satisfied.
