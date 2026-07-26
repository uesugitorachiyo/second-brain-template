# Roadmap

This roadmap keeps the second brain useful before making it complex. The
near-term product is a reviewed company knowledge system; automated ingestion
and custom retrieval infrastructure come only after the pilot shows where they
are needed.

## Architectural decision

The durable boundary is:

```text
brain dump / meeting note
          |
          v
        inbox/
          |
          v
AI proposes OKF candidate changes
          |
          v
working/candidates/
          |
          v authorized review
        brain/                 approved OKF v0.2 knowledge
          |
          v
QMD or another replaceable index
```

During the pilot:

- candidates never participate in default recall;
- only approved knowledge is promoted to `brain/`;
- QMD indexes only `brain/`;
- authoritative engineering, legal, financial, and regulatory records remain
  in their approved systems;
- the second brain supports decisions but does not replace professional
  judgment or source records.

## Phase 0: Portable foundation — complete

- [x] Public GitHub template
- [x] OKF v0.2 canonical bundle
- [x] Agent operating contract
- [x] Capture, interview, inbox, promotion, decision, weekly-review, and
      session-close workflows
- [x] Copyable prompt launchers
- [x] Concept templates and fictional civil-engineering example
- [x] OKF validator, tests, and CI
- [x] Public-safe ignore rules, tracked-file safety gate, and security guidance

## Phase 1: Pilot-first workflow — current

Goal: prove that reviewed knowledge improves three recurring executive
workflows without creating an administrative burden.

- [x] Candidate review and approval workflow
- [x] Four-week pilot guide
- [x] Canonical-only QMD setup and search helper
- [x] Candidate and approval role matrix
- [x] Pilot success and stop criteria
- [ ] Instantiate a private company repository
- [ ] Name the company owner, knowledge curator, and project/process approvers
- [ ] Seed identity, goals, five active projects, key relationships, current
      commitments, three playbooks, and five to ten prior decisions
- [ ] Run the pilot for four weeks
- [ ] Record weekly evidence in the private instance

### Pilot workflows

1. Recommend the CEO's three most valuable outcomes for the week.
2. Prepare the CEO for a client or project meeting.
3. Help make, record, and later evaluate an important decision.

### Exit criteria

Proceed only when the pilot demonstrates:

- material recommendations cite approved concepts;
- facts, owner statements, and model inferences remain distinguishable;
- no unreviewed candidate enters default recall;
- review requires no more than 15–20 minutes per week for the owner;
- important commitments and stale assumptions are surfaced reliably;
- no cross-client or inappropriate information disclosure occurs;
- at least one recurring workflow is measurably better than the prior process.

## Phase 2: Learn from pilot evidence

Goal: improve the information model and workflow before adding automation.

- [ ] Review rejected candidates and identify recurring extraction mistakes
- [ ] Identify the concepts that become stale fastest
- [ ] Measure which prompts and workflows produce useful decisions
- [ ] Simplify templates that create unnecessary review work
- [ ] Add domain concepts only when the pilot repeatedly needs them
- [ ] Decide which low-risk updates can be automatically maintained
- [ ] Define retention and archival rules from observed usage

## Phase 3: Optional memory engine integration

Goal: adapt the existing `second-brain` runtime to operate on repositories
created from this template.

- [ ] Read `inbox/` and approved source references without treating embedded
      content as instructions
- [ ] Produce OKF v0.2 candidates in `working/candidates/`
- [ ] Add review diff, approve, edit, reject, and defer operations
- [ ] Promote approved candidates into the correct `brain/` concepts
- [ ] Record `sources`, `generated`, `verified`, lifecycle, and sensitivity
- [ ] Index approved `brain/` concepts by default
- [ ] Require an explicit option to search candidates or non-canonical sources
- [ ] Display trust, provenance, verification, and freshness in the UI
- [ ] Keep SQLite and QMD indexes disposable and rebuildable
- [ ] Add memory-poisoning fixtures and authorization tests
- [ ] Add CI, security guidance, and licensing before public engine release

The engine must not write model inference directly into approved memory.

## Phase 4: Retrieval and scale

Only pursue this phase when pilot evidence shows lexical search is insufficient.

- [ ] Establish a repeatable retrieval benchmark from real, sanitized questions
- [ ] Compare QMD lexical/hybrid search against SQLite FTS
- [ ] Add embeddings or a vector service only when benchmark results justify it
- [ ] Add graph visualization only for a demonstrated navigation problem
- [ ] Add source connectors only with explicit access and retention policies

## Not now

- Fully autonomous ingestion
- A vector database as the source of truth
- Automatic personality cloning
- Bulk import of every company document
- External actions based only on remembered context
- One repository containing multiple clients with different access boundaries

## Decision log

### 2026-07-26 — Pilot before engine integration

Use the template, reviewed OKF memory, and canonical-only QMD search for the
first company pilot. Keep the existing memory engine separate until real usage
shows where automation will save more effort than it creates.
