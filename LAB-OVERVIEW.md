# Lab overview

A walkthrough guide to what's in this repo, as of 2026-12-06. Nothing needs to be run; follow the links.

## 1. What this is

**The question:** can one set of AI-assisted delivery workflows adapt to a client's own templates, standards and decision authority, without hardcoding any of them into the prompts?

**The scenario:** a fictional bank with two change requests, both classified "Moderate digital-channel enhancement".

| Change | What it is | How far it got |
|---|---|---|
| [CR-2026-0147](enterprise-inputs/changes/CR-2026-0147/intake-record.md) | Replace a debit card through digital banking | Intake → requirements → current state → provisional solution design |
| [CR-2026-0193](enterprise-inputs/changes/CR-2026-0193/intake-record.md) | Manage recurring bill payments through digital banking | Intake review only |

There's no banking application here. The "product" is Markdown artifacts, the Claude Code skills that produce them, and one Python checker.

## 2. Architecture

```mermaid
flowchart TB
    you(["User"])
    evidence[("Client evidence<br/>enterprise-inputs/")]

    subgraph orchestration["Claude Code orchestration"]
        claude["Main agent"]
        skillset["Four delivery skills"]
    end

    subgraph independent["Independent review"]
        reviewer["Reviewer subagent"]
        writeguard["Write-guard hook"]
    end

    outputs[("Delivery artifacts<br/>delivery/")]

    subgraph consistency["Git-triggered consistency check"]
        precommit["Git pre-commit hook"]
        check["Python checker<br/>+ YAML config"]
    end

    you -->|"invokes skills, decides"| claude
    claude -->|"runs"| skillset
    claude -->|"delegates on request"| reviewer
    evidence --> skillset
    evidence --> reviewer
    skillset <-->|"read and write"| outputs
    outputs -->|"requirements"| reviewer
    reviewer -->|"tries to write"| writeguard
    writeguard -->|"new report only"| outputs
    you -->|"git commit"| precommit
    precommit -->|"if requirements staged"| check
    check -->|"checks"| outputs
```

Skills hand over through files, and a person decides when each one runs. Claude can also run the checker directly, without a commit.

<details>
<summary><strong>Detailed Technical Architecture</strong></summary>

```mermaid
flowchart TB
    user(["User"])
    main["Claude Code main agent<br/>guided by CLAUDE.md"]

    subgraph inputs["enterprise-inputs/ (client evidence)"]
        rules["templates, standards, guidance<br/>(reusable)"]
        change["changes/CR-id<br/>(one change)"]
    end

    subgraph skills[".claude/skills/ (user-invoked)"]
        s1["intake-review"]
        s2["requirements-elaboration"]
        s3["current-state-impact"]
        s4["target-state-solution-design"]
    end

    subgraph review["Independent review (on request)"]
        agent["requirements-reviewer<br/>subagent"]
        guard["write-guard hook<br/>(PreToolUse)"]
    end

    subgraph delivery["delivery/CR-id/ (our outputs)"]
        d1["intake assessment"]
        d2["requirements/"]
        d5["requirements-reviews/"]
        d3["current-state/"]
        d4["solution-design/"]
        base["baselines/"]
    end

    subgraph checks["Deterministic checks"]
        cfg["config/delivery-workflow.yaml"]
        checker["tools/check-consistency.py"]
        hook[".githooks/pre-commit"]
    end

    user -->|"slash commands, decisions"| main
    main -->|"records client answers"| change
    main --> skills
    main -->|"delegates when asked"| agent
    inputs -->|"read fresh each run"| skills
    inputs --> agent

    s1 --> d1
    s2 --> d2
    s3 --> d3
    s4 --> d4
    d2 --> s3
    d2 --> s4
    d3 --> s4

    d2 --> agent
    agent --> guard
    guard -->|"new report only"| d5
    d5 -->|"findings"| s2

    cfg --> checker
    hook -->|"staged requirements changes"| checker
    main -->|"runs, per CLAUDE.md"| checker
    d2 --> checker
    d3 --> checker
    d4 --> checker
    checker <-->|"compare / record if authorized"| base
```

**No arrow runs from one skill to the next.** Skills hand over through files, and a person decides when each one runs.

</details>

## 3. What's implemented

### Skills (instructions Claude follows)

All four set `disable-model-invocation: true`, so Claude can't start them on its own.

| Skill | What it does | Example output |
|---|---|---|
| [intake-review](.claude/skills/intake-review/SKILL.md) | Checks an intake record against the client's readiness standard and tracks clarifications | [CR-2026-0193 assessment](delivery/CR-2026-0193/intake-readiness-assessment.md) |
| [requirements-elaboration](.claude/skills/requirements-elaboration/SKILL.md) | Runs discovery rounds, writes the feature and stories, and processes review findings | [user-stories.md](delivery/CR-2026-0147/requirements/user-stories.md) |
| [current-state-impact](.claude/skills/current-state-impact/SKILL.md) | Inventories components, interfaces and gaps. Proposes no target state | [current-state-assessment.md](delivery/CR-2026-0147/current-state/current-state-assessment.md) |
| [target-state-solution-design](.claude/skills/target-state-solution-design/SKILL.md) | Drafts one provisional design with options, decisions and open items | [solution-design.md](delivery/CR-2026-0147/solution-design/solution-design.md) |

The CR-2026-0147 intake assessment was written before the `intake-review` skill existed. CR-2026-0193 is the one that shows the skill's output.

### Independent reviewer (subagent plus hook)

- [requirements-reviewer](.claude/agents/requirements-reviewer.md) reviews in a separate context and is told not to read the workflow's self-assessment until its own findings are final. It has Read, Glob, Grep and Write, but no shell. [Its one report so far](delivery/CR-2026-0147/requirements-reviews/independent-review-001.md) had no blocking findings.
- [requirements-reviewer-write-guard.ps1](.claude/hooks/requirements-reviewer-write-guard.ps1) lets the reviewer create a new, numbered report and blocks any other write. It's declared in the agent's frontmatter, so it applies only to that agent. It's the repo's only Claude Code hook.

### Consistency checking (ordinary code)

- [delivery-workflow.yaml](config/delivery-workflow.yaml#L38) defines three artifact families (`requirements`, `current-state`, `target-state`), their dependencies and ID formats. It holds no client rules.
- [check-consistency.py](tools/check-consistency.py) checks required files, links, IDs and [freshness](tools/check-consistency.py#L647). Freshness compares upstream content hashes with a [recorded baseline](delivery/CR-2026-0147/baselines/target-state.json).
- [pre-commit](.githooks/pre-commit) runs the checker only when files under `delivery/<CR-id>/requirements/` are staged. Invalid config and errors in staged files block the commit; staleness only warns. Each clone must opt in with `git config core.hooksPath .githooks`.
- [Tests](tools/tests/test_check_consistency.py) exist but currently fail (see [section 6](#6-boundaries-and-whats-missing)).

### Enforced or just instructed?

| Enforced by code or configuration | Relies on Claude following instructions |
|---|---|
| Skills start only when the user invokes them | Skills treat `enterprise-inputs/` as read-only |
| Reviewer can only add a new report | Each skill writes only its own files |
| Broken links or IDs in staged files block a commit that touches requirements, once the Git hook is on | Skills stop when prerequisites are missing |
| `record-baseline` refuses to run without `--user-authorized` | Claude passes that flag only after the user really has authorized it |
| | Claude runs the checker before downstream work ([CLAUDE.md](CLAUDE.md)) |

## 4. One example, end to end: the half-failed replacement

*A customer reports a card stolen. The bank disables the card, but the replacement request then fails. What do we tell the customer?*

1. **Requirements accepted.** The business owner [accepts the package](enterprise-inputs/changes/CR-2026-0147/business-acceptance.md). It doesn't cover this case.
2. **Current state finds the gap.** [Technical evidence](enterprise-inputs/changes/CR-2026-0147/current-state-technical-clarification.md#2-cs-02-loststolen-transaction-boundary) shows it can happen. It's logged as `CSG-005` in the [gap register](delivery/CR-2026-0147/current-state/current-state-assessment.md), not papered over.
3. **Design asks instead of guessing.** The first design pass raises it as business question `SOI-03` in the [open items](delivery/CR-2026-0147/solution-design/solution-open-items.md).
4. **The client decides.** The owner's answer is [recorded as client evidence](enterprise-inputs/changes/CR-2026-0147/solution-design-clarification.md#soi-03-customer-outcome-after-partial-failure).
5. **Requirements change, under control.** [AC16 and AC17](delivery/CR-2026-0147/requirements/user-stories.md#L58) are added. The business analyst [verifies the wording](enterprise-inputs/changes/CR-2026-0147/soi-03-refinement-verification.md), a [Git comparison](delivery/CR-2026-0147/requirements-change-verification/soi-03-package-comparison.md) shows no other business content changed, and the owner confirms acceptance.
6. **Downstream catches up.** Current state marks `CSG-005` resolved. The revised design proposes [AD-05](delivery/CR-2026-0147/solution-design/solution-design.md#L428): check the card's real status, tell the customer only what's confirmed, and refer the case to Card Servicing Operations.

**Where the checker fits:** it didn't exist yet. Step 6 relied on people and skills noticing that downstream work was out of date, which is the kind of gap the checker now covers.

Today it reports 19 PASS for CR-2026-0147. To see a failure, I edited AC17 in a throwaway clone (output trimmed):

```text
WARN  STALE  CR-2026-0147 current-state <- requirements: Upstream requirements changed substantively since the baseline (1 file(s)).
      follow-up: /current-state-impact CR-2026-0147 (requires user authorization)
WARN  STALE  CR-2026-0147 target-state <- requirements: Upstream requirements changed substantively since the baseline (1 file(s)).
      follow-up: /target-state-solution-design CR-2026-0147 (requires user authorization)
Summary: 17 PASS, 2 STALE | errors 0 (blocking 0), warnings 2 | exit 0
```

The pre-commit hook printed the same warnings and let the commit through. Nothing was regenerated; that's the user's call.

## 5. Key decisions and lessons

**Decisions**

- **Client rules are data, not prompt text.** Skills find the applicable templates and standards at run time, and stop or log a gap if none apply.
- **Client evidence and our analysis live apart.** A chat answer doesn't count until it's recorded under `enterprise-inputs/` with its source.
- **Files are the workflow state.** Work can pause for a client answer and resume in a new session.
- **AI for judgment, code for facts.** Claude judges meaning; Python handles hashes, links and IDs.
- **Staleness warns, it doesn't block.** Upstream changes are normal, and a person decides whether downstream work needs a refresh.

**Lessons**

- **Later stages improve earlier ones.** The most useful requirements question came out of technical analysis, so the workflow has to loop back.
- **Unknowns need somewhere to live.** Gap registers and open-item IDs give the model an alternative to filling blanks plausibly.
- **A green check is easy to over-read.** The current baselines are `attested-existing`: a starting point, not proof that the artifacts were in sync.
- **Traceability gets wordy.** The [discovery log](delivery/CR-2026-0147/requirements/requirements-discovery-log.md) alone is about 120 KB for one story.

## 6. Boundaries and what's missing

**Deliberate limits**

- The solution design is **provisional**. Its self-check says "Ready for architecture review with stated conditions"; no architecture review or formal control assessment has happened.
- The design skill supports one clarification and revision cycle. That's a lab limit, not client policy.
- The checker doesn't track `enterprise-inputs/`, intake outputs or review reports, and it can't judge meaning.

**Known issues**

- **The test suite is out of date.** On 2026-12-06 it ended with 22 errors. Its setup tries to commit tooling that is now already committed, so Git has nothing to commit. With that patched in a throwaway clone, 17 of 27 tests still failed; the failures I looked at came from tests expecting no baselines to exist yet. The checker and hook did work when run directly.
- The write guard calls Windows `powershell` and uses Windows paths, so it won't work as is on macOS or Linux.

**Not built**

- Skills for control assessment, detailed design, implementation, testing or release
- Jira, Confluence or SharePoint integration (client input is added to the repo as files)
- CI, or any automatic chaining of skills
- Proof that this adapts to a second client: both changes use the same client and classification
