# Second Brain Template

A local-first, agent-friendly template for building a personal or company
second brain with plain Markdown, Git, and the
[Open Knowledge Format (OKF) v0.2](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md).

This repository is the operating system for a second brain, not a populated
brain. It provides:

- a canonical OKF v0.2 knowledge bundle in `brain/`;
- safe capture, review, promotion, and maintenance workflows;
- copyable prompt starters for common sessions;
- templates for facts, preferences, goals, decisions, people, projects, and
  playbooks;
- a four-week company pilot and candidate approval boundary;
- optional canonical-only QMD search with an `rg` fallback;
- a small fictional civil-engineering example;
- local validation and GitHub Actions checks.

## Mental model

```text
brain dump + documents
          |
          v
        inbox/             unprocessed, possibly contradictory
          |
          v
   candidate memories      extracted and labeled
          |
          v human review
        brain/             canonical OKF v0.2 bundle
          |
          v
       advice              cites relevant concepts and labels inference
          |
          v
decision + outcome         feeds the decision journal
```

The model may capture freely, but it must not silently turn an inference into a
fact or preference. Identity, goals, policies, commitments, and sensitive
relationships require explicit review before they become canonical.

## Repository map

| Path | Role | Authoritative? |
| --- | --- | --- |
| `brain/` | Canonical OKF v0.2 knowledge bundle | Yes |
| `inbox/` | Raw brain dumps and unprocessed captures | No |
| `sources/` | Original evidence or references | Evidence only |
| `working/candidates/` | Proposed memories awaiting review | No |
| `working/` | Other drafts and temporary analysis | No |
| `archive/` | Retired material | No |
| `workflows/` | Detailed operating procedures | Yes, for agent behavior |
| `prompts/` | Short copyable workflow launchers | No |
| `templates/` | Structures for new concepts | Yes |
| `schemas/` | Repository profile and governance conventions | Yes |
| `examples/` | Fictional learning material | No |

Only the contents of a `brain/` directory constitute an OKF bundle. Files
elsewhere in the repository are supporting material and are not required to be
OKF concepts.

## Five-minute setup

1. Create a **private** repository from this template for real personal or
   company use.
2. Copy `brain.example.yaml` to `brain.yaml` and replace the placeholders.
3. Read `SECURITY.md` before adding documents or personal information.
4. Open your preferred AI agent in the repository.
5. Copy the prompt from `prompts/guided-brain-dump.md` into the agent.
6. Review the proposed memories before approving changes to `brain/`.
7. Optionally run `make search-setup` to index only canonical `brain/` with
   QMD.
8. Commit the reviewed baseline.

`brain.yaml` is ignored by default so a public fork does not accidentally
publish identifying configuration. In a private repository, you may choose to
track it after reviewing its contents.

## Daily use

- Capture quickly with `prompts/quick-brain-dump.md`.
- Process accumulated captures with `prompts/process-inbox.md`.
- Approve, edit, reject, or defer candidates with
  `prompts/review-candidates.md`.
- Ask for advice with `prompts/help-me-decide.md`.
- Finish a work session with `prompts/close-session.md`.
- Reconcile goals, commitments, and stale knowledge weekly with
  `prompts/weekly-review.md`.

The short prompts delegate to detailed files in `workflows/`. Update the
workflow once instead of copying a long instruction block into many prompts.

## Company pilot

Read `PILOT.md` before creating a real company instance. It defines the
four-week scope, approval roles, weekly evidence, success criteria, and stop
conditions.

The pilot intentionally uses:

```text
inbox/ -> working/candidates/ -> human approval -> brain/ -> QMD
```

It does not integrate the separate memory engine yet. The staged integration
plan lives in `ROADMAP.md`.

## OKF v0.2 profile

The canonical `brain/` bundle follows OKF v0.2:

- its root `index.md` declares `okf_version: "0.2"`;
- every concept document has YAML frontmatter and a non-empty `type`;
- `index.md` and `log.md` are reserved files;
- provenance uses `sources`;
- authorship and review use `generated` and `verified`;
- lifecycle uses `status` and `stale_after`;
- actors follow `human:<id>`, `process:<id>`, or `<producer>/<version>`;
- concept relationships use standard Markdown links.

The template adds producer-defined fields such as `sensitivity`, `basis`,
`confidence`, `scope`, and `review_due`. OKF explicitly permits additional
frontmatter fields. See `schemas/okf-v0.2-profile.md`.

## Validation

Install the one development dependency and run the checks:

```bash
python -m pip install -r requirements-dev.txt
make check
```

`make check` validates OKF, runs the unit tests, and scans tracked paths and
text for common sensitive artifacts and secret markers.

Validate another bundle:

```bash
python tools/validate_okf.py path/to/brain
```

The validator fails only on OKF conformance errors. Broken links and missing
recommended metadata are reported as warnings because OKF v0.2 requires
consumers to tolerate them.

## Canonical search

QMD is optional. The helper refuses to query a collection with the expected
name when that collection points outside this repository's `brain/`.

```bash
make search-setup
make search Q="client commitment"
make search-refresh
make search-status
```

Only `brain/` is added to the QMD collection. `inbox/`, sources, working
candidates, examples, prompts, and workflows do not participate in default
recall. If QMD is unavailable or not configured, `make search` falls back to a
literal `rg` search scoped to `brain/`.

## Creating a company-specific brain

Keep the reusable template separate from every real company:

```text
second-brain-template/       public reusable template
acme-ceo-brain/              private company instance
other-client-brain/          separate private instance
```

Do not use folders in one repository as access-control boundaries between
clients. A law firm, regulated business, or company with sensitive HR,
financial, engineering, or tenant information may require additional
repositories or an external document system with stronger permissions.

## Project status

This is an intentionally small v0.1 foundation. The current phase is a
pilot-first workflow using inspectable files, reviewed memory, and
canonical-only search. See `ROADMAP.md`.

## License

MIT. See `LICENSE`.
