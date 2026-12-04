# Working checks, readiness and clarifications

The readiness view here is a **working self-check by the design workflow** of whether the provisional design is ready to go to the client's architecture review. It is not architecture approval, not a control conclusion, not design-owner endorsement and not an independent review. If the client defines terminology for this, use it instead of the outcomes below.

## 1. Consistency checks

Run first; fix defects in owned artifacts before writing. Record each as **Pass** or **Defect fixed** (workflow terms), with a one-line note where useful.

| # | Check |
|---|---|
| 1 | Every `[Fact]` cites a registered client source within its recorded authority and scope; none rests on a delivery output, recorder's note or reasoning. |
| 2 | No requirement or acceptance criterion is restated more strongly, narrowly or broadly than the accepted package; every tension is an `XA` item. |
| 3 | Assumptions and constraints are separate; each assumption has its required fields and stands in for no gap or business decision. |
| 4 | Every material choice has an `AD` with genuine alternatives (or the reason only one was viable); no trivial choice is padded with alternatives. |
| 5 | No decision is worded or statused as decided or approved without recorded client evidence; every *Escalation required* decision names the authority as the client material does. |
| 6 | Every current-state gap has exactly one design disposition; none is treated as closed without a resolving source; differences from the current-state triage are explained. |
| 7 | Every component and interface in the design is a current-state key or a `TCMP`/`TIF` entry; each carries one impact (reused unchanged · modified · new · unresolved) consistent with its decisions. |
| 8 | Diagrams agree with the design: every node and edge maps to a design entry, every in-scope entry with an established or proposed relationship appears, and established, proposed and conditional interactions are visibly distinct. |
| 9 | Every story appears in traceability; no requirement is shown as covered while its open item remains. |
| 10 | Every required and conditionally required template section and supporting output is present, or marked "Not applicable" with a reason. |
| 11 | No person, role assignment, reviewer, owner, date or external identifier appears without client evidence. |
| 12 | Detail stays at the level the applicable design standard sets. |
| 13 | Every `SOI`, `XA`, `RSK` and gap referenced anywhere exists in its home, and vice versa. |
| 14 | Every owned artifact states its provisional status and that it is not approved. |

## 2. Readiness self-check

Assess the applicable solution readiness standard **in its own structure and wording**, expectation by expectation, then the applicable design standard's expectations for evidence, assumptions, alternatives, unknowns and level of detail. Then confirm the following dimensions are covered; add a row only for one the client material does not already address:

business alignment · architecture coherence · major component responsibilities · integrations and data flows · feasibility · material assumptions · security, privacy and control considerations · operational viability · traceability · unresolved decisions · readiness for architecture review.

For each expectation give a working status, the evidence (design sections, `AD`, `REF`) and the open items involved:

| Status | Meaning |
|---|---|
| **Supported** | The design and evidence support it. |
| **Supported with conditions** | Supported, but relies on assumptions or open items that the client material allows to be carried as approval conditions, open risks or later activities. Name them. |
| **Partly supported** | Some of it is not yet supported. Say what and why. |
| **Not supported** | The design or evidence does not support it. |
| **Not applicable** | With a reason. |

Control-related expectations are assessed only for whether considerations are identified, follow-up is determined and no known issue invalidates the design. Never record a control conclusion.

## 3. Readiness outcome

Derive the outcome from the assessment, never from the artifacts being structurally complete.

| Outcome | Use when |
|---|---|
| **Ready for architecture review** | Every expectation is Supported or Not applicable, and every open item may legitimately remain open under the applicable readiness standard. |
| **Ready for architecture review with stated conditions** | No expectation is Not supported, nothing could reasonably force a fundamentally different architecture, but some expectations are Supported with conditions or Partly supported in ways the client material allows to proceed as approval conditions or open risks. List the conditions. |
| **Not ready for architecture review** | Any expectation is Not supported; any open item could reasonably force a fundamentally different architecture; a material design-driven business decision is unresolved; or a known issue makes the design infeasible. Name each reason. |

State that the outcome is a working view and that architecture approval rests with the review authority the client material names.

## 4. Selecting material clarifications

Raise a clarification only if its answer could:

- change the recommended direction of an `AD`, or let a *Holds decision* decision be finalized;
- invalidate the proposed architecture (a *Could invalidate* gap);
- supply a business decision the design needs from the business authority.

Keep the set **small**: the few items that most shape the architecture. If many seem necessary, the prerequisites are likely weak; report that instead of expanding the list. Everything else is an open item for architecture review or a later activity, not a clarification.

Classify each clarification by what can resolve it:

| Type | Resolved by |
|---|---|
| **Technical evidence** | The role the client material makes authoritative for that system or matter. |
| **Business decision** | The business authority the client material assigns for the change. |
| **Control assessment** | The appropriate control function through its own assessment. The design states what it needs and what changes depending on the outcome; it does not ask the function to pre-approve anything. |
| **Architecture authority** | The architecture or enterprise authority the client material names for exceptions or decisions outside the design owner's authority. |

For each: the question; the `AD`, gap or requirement it affects; what would change for each plausible answer; the authority or role, and a person only where client evidence assigns them, otherwise "Not established". Persist them in `solution-open-items.md` before presenting them. Do not answer them by inference.
