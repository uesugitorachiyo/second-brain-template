# OKF v0.2 Repository Profile

The canonical `brain/` directory and every example `brain/` directory are
Open Knowledge Format v0.2 bundles.

## Hard conformance rules

The template validator enforces the three OKF v0.2 conformance requirements:

1. Every non-reserved Markdown concept contains parseable YAML frontmatter.
2. Every concept has a non-empty `type`.
3. Reserved `index.md` and `log.md` files follow their required structures.

The root `index.md` declares:

```yaml
---
okf_version: "0.2"
---
```

Nested indexes and all log files have no frontmatter.

## Recommended OKF fields

```yaml
type: Preference
title: Concise client updates
description: The owner prefers short client updates that lead with decisions.
tags: [communication, clients]
generated:
  by: second-brain-agent/0.1
  at: 2026-07-26T12:00:00-07:00
verified:
  - by: human:owner
    at: 2026-07-26T12:10:00-07:00
status: stable
stale_after: 2027-01-26
sources:
  - id: interview-1
    resource: /references/onboarding-interview.md
    title: Onboarding interview
    author: human:owner
```

Use a `sources[].id` as the label for a Markdown footnote when attributing a
specific claim.

## Actor convention

- Human: `human:<id>`
- Process: `process:<id>`
- Agent or tool: `<producer>/<version>`

A concept is unverified when `verified` is absent, machine-confirmed when only
non-human actors verified it, and human-reviewed when any `human:<id>` actor
verified it.

## Lifecycle

OKF v0.2 permits:

- `draft`
- `stable`
- `deprecated`

An absent `status` means `stable`. Use an absolute `YYYY-MM-DD` date for
`stale_after`.

## Producer-defined extensions

OKF permits producers to add fields. This template uses:

| Field | Purpose |
| --- | --- |
| `sensitivity` | Handling classification; not an access-control mechanism |
| `basis` | Whether a personal memory was stated, observed, or inferred |
| `confidence` | Confidence in an inference or preference pattern |
| `scope` | Where a preference, rule, or fact applies |
| `strength` | Weak, medium, or strong preference intensity |
| `review_due` | Planned human review date independent of staleness |
| `owner` | Accountable actor for a goal, decision, project, or playbook |

`confidence` must never be treated as an OKF credibility or trust score. Trust
is derived from `verified`; source credibility is assessed from objective
signals recorded under `sources`.

## Links

Use standard Markdown links. Prefer bundle-absolute links for concepts:

```markdown
See the [annual goal](/goals/annual-growth.md).
```

Broken links are warnings, not conformance failures, because OKF v0.2 requires
consumers to tolerate not-yet-written concepts.
