# Workflow: Promote Memory

## Purpose

Move an approved candidate into canonical OKF v0.2 memory with traceability and
minimal duplication.

## Preconditions

- The candidate and target concept are clear.
- Required human review has occurred.
- Sensitivity permits repository storage.
- Contradictions have been resolved or explicitly recorded.

## Procedure

1. Select the closest template from `templates/`.
2. Prefer updating an existing focused concept over creating a duplicate.
3. Use a descriptive lowercase filename with hyphens.
4. Add required `type` and useful `title` and `description`.
5. Record `sources` when the concept derives from evidence.
6. Record the current producer in `generated`.
7. Record a `verified` event only for actual verification.
8. During the pilot, promote approved current knowledge as `stable`. Keep
   incomplete or unapproved candidates outside `brain/`. Use `deprecated` when
   a retained concept is no longer current.
9. Add `stale_after` or `review_due` when the concept can age.
10. Add standard Markdown links to related concepts.
11. Update the containing `index.md`.
12. Add a dated `brain/log.md` entry.
13. Run the OKF validator.
14. Refresh the optional canonical search index when it is configured.

## Editing rules

- Preserve unknown frontmatter fields.
- Preserve useful history; do not erase conflicting prior rationale without
  explanation.
- Avoid copying entire source documents into the concept.
- Attribute specific sourced claims with footnotes keyed to `sources[].id`.
- Never represent model synthesis as human verification.

## Completion report

List:

- concepts created or updated;
- provenance added;
- verification state;
- unresolved uncertainty;
- validation result.
