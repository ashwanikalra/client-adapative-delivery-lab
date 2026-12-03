# Contract: `delivery/<CR-id>/current-state/current-state-interfaces.md`

Structured inventory of **current** interfaces and interactions relevant to the change. It is a working input to target-state design, not the client's interface inventory for the Solution Design and not an API specification: no operations, fields, schemas or error codes beyond what the evidence states and the impact assessment needs. Labels, impact terms and keys follow [../classification.md](../classification.md).

Include only interactions the evidence establishes as existing. A capability the evidence says does not exist is recorded as a limitation of an existing interface or component, never as an interface entry.

## Structure

```markdown
# Current-State Interfaces (Working): <CR-id>

> Working artifact of the current-state-impact workflow. Not a client artifact, not the Solution
> Design interface inventory and not an interface specification. Describes current interactions only.

**Last updated:** <YYYY-MM-DD>

IF keys are workflow keys, not client interface identifiers.

<workflow terminology statement>

## Summary
| Key | Source → Target | Interaction style | Impact classification | Gaps |

## Interfaces

### IF-nn: <source name> → <target name>
- **Source:** CMP-nn <name>
- **Target:** CMP-nn <name>
- **Purpose:**
- **Current interaction style:** <as stated: e.g. synchronous request/response, asynchronous> | Not established [Gap: …]
- **Authoritative system or responsibility boundary:**
- **Significant data movement:**
- **Current behaviour or limitation:**
- **Impact classification:** <term> — <basis>
- **Evidence source:** SRC-nn, …
- **Relevant evidence gap:** <IDs> | None

## History
```

## Rules

- Record the interaction style exactly as evidence states it. Do not infer synchronous or asynchronous behaviour.
- Where one end is a process or tooling rather than a named component, use the evidence's wording and say it is not an inventoried component.
