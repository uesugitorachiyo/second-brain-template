# Four-Week Company Pilot

This pilot tests whether a reviewed second brain improves real executive work.
It does not test how much data can be imported or how autonomous an agent can
become.

Use a private repository created from this public template.

## Pilot scope

Test three workflows:

1. Weekly executive priorities
2. Client or project meeting preparation
3. Decision support and outcome review

Do not use the pilot to automate external messages, contractual commitments,
engineering conclusions, legal advice, financial transactions, or regulatory
filings.

## Roles and approval

| Knowledge | Required approver |
| --- | --- |
| Owner identity, values, goals, taste, and risk tolerance | Owner or CEO |
| Company strategy and policy | Authorized executive |
| Client scope and commitments | Project or relationship owner |
| Project status and risk | Project manager |
| Playbooks and procedures | Process owner |
| Tags, links, indexes, and formatting | Automatic |
| Model inference | Relevant human before promotion |
| Raw capture | No promotion approval; remains non-canonical |

One person may hold several roles in a small pilot. Name the role explicitly
rather than assuming that repository access grants approval authority.

## Before week one

1. Create a private repository from this template.
2. Copy `brain.example.yaml` to `brain.yaml`.
3. Identify the owner, knowledge curator, and project/process approvers.
4. Confirm where authoritative records remain.
5. Confirm that restricted data will not enter Git.
6. Run:

   ```bash
   python -m pip install -r requirements-dev.txt
   make check
   make search-setup
   ```

7. Complete `prompts/guided-brain-dump.md`.

Run `make search-refresh` after promoting approved concepts so QMD sees the
latest canonical state.

## Seed set

Start small:

- owner profile and communication preferences;
- current company goals and anti-goals;
- five active projects;
- key professional relationships;
- current commitments and deadlines;
- three recurring playbooks;
- five to ten previous decisions with known outcomes.

Do not bulk-import the document archive.

## Week one: establish the baseline

- Run two or three guided brain-dump sessions.
- Promote only owner-confirmed identity, goals, boundaries, and preferences.
- Add the initial projects and commitments.
- Ask the brain for weekly priorities.
- Record what was missing, incorrect, or unnecessarily verbose.

## Week two: meeting preparation

- Prepare for at least two real meetings.
- Check every material statement against an approved concept or source.
- After each meeting, capture commitments and changed assumptions.
- Review candidates in one batch using `prompts/review-candidates.md`.

## Week three: decisions and outcomes

- Use `prompts/help-me-decide.md` for at least two decisions.
- Record context, options, rationale, assumptions, and revisit triggers.
- Revisit one previous decision with a known outcome.
- Capture what the result teaches about the owner's judgment.

## Week four: operational review

- Run the weekly review.
- Identify stale concepts and unowned commitments.
- Measure review time and candidate rejection.
- Decide which repeated steps should be automated.
- Record the continue, change, or stop decision.

## Weekly evidence

Record the following in the private instance:

| Measure | Question |
| --- | --- |
| Citation quality | Did material advice cite approved concepts? |
| Epistemic clarity | Were fact, statement, and inference distinguishable? |
| Commitment recall | Were important promises and dates surfaced? |
| Review time | How many minutes did approval require? |
| Candidate quality | How many candidates were rejected or materially edited? |
| Freshness | Which concepts became stale or misleading? |
| Workflow value | Which task became faster or better? |
| Safety | Was any information exposed outside its permitted scope? |

## Success criteria

Continue when:

- at least one pilot workflow is meaningfully better;
- review remains below 15–20 minutes per week for the owner;
- material recommendations use approved knowledge;
- candidates do not leak into normal search;
- commitments and stale assumptions are surfaced reliably;
- the owner recognizes their goals and judgment in the advice.

## Stop or redesign criteria

Pause when:

- the repository receives restricted or improperly shared information;
- the owner cannot tell why the system made a recommendation;
- approval becomes a larger burden than the workflow it replaces;
- model inferences repeatedly appear as facts;
- staff begin treating the second brain as an authoritative engineering,
  contractual, legal, or financial record;
- cross-client access boundaries cannot be enforced.

## End-of-pilot decision

Choose one:

- **Continue manually**: the workflow is useful and review volume is low.
- **Automate selected steps**: adapt the memory engine only for repeated,
  measured bottlenecks.
- **Redesign**: the content model or approval roles are wrong.
- **Stop**: the system does not create enough value or cannot be operated
  safely.

The engine integration planned in `ROADMAP.md` begins only after this decision.
