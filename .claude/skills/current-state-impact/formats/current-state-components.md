# Contract: `delivery/<CR-id>/current-state/current-state-components.md`

Structured component and impact inventory. It is a working input to target-state design, **not** the client's impacted-component inventory for the Solution Design. Labels, impact terms, confidence and keys follow [../classification.md](../classification.md).

Include each application, service or component the evidence names as relevant to the change, including existing tooling it names. People and manual roles (customers, staff) are not components; they appear in the flow diagram. Do not add a component the evidence does not name.

## Structure

```markdown
# Current-State Components (Working): <CR-id>

> Working artifact of the current-state-impact workflow. Not a client artifact and not the
> Solution Design impacted-component inventory. Describes current components only.

**Last updated:** <YYYY-MM-DD>

CMP keys are workflow keys, not client system identifiers. Component names are as the evidence gives them.

<workflow terminology statement>

## Summary
| Key | Name | Impact classification | Confidence | Gaps |

## Components

### CMP-nn: <name as in evidence>
- **Current responsibility:** <statement> [Fact: SRC-nn]
- **Technical owner / authoritative role:** <as recorded, with source> | Not established [Gap: …]
- **Relevance to the change:**
- **Current behaviour:**
- **Impact classification:** <term>
- **Reason / evidence for classification:**
- **Evidence source:** SRC-nn, …
- **Assumption / gap reference:** <IDs> | None
- **Confidence:** <term>

## History
```

## Rules

- Name a lead or person only as the evidence names them, in the capacity it states. Do not call them a representative, approver or owner unless client evidence does.
- A component superseded or removed from scope keeps its key and moves to History with the cause.
