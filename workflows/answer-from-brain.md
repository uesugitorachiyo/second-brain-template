# Workflow: Answer From the Brain

## Purpose

Answer questions using relevant canonical knowledge without treating the whole
repository as equally trustworthy.

## Retrieval

1. Begin at `brain/index.md`.
2. Select the smallest relevant branches.
3. Read concept frontmatter before relying on the body.
4. Consider:
   - `status`;
   - `stale_after`;
   - `verified`;
   - provenance;
   - sensitivity;
   - related concept links.
5. Use inbox or working material only when explicitly requested, and label it
   non-canonical.

## Response contract

For substantive advice, separate:

1. Known facts
2. Relevant goals, constraints, and preferences
3. Assumptions and inferences
4. Conflicts or stale knowledge
5. Answer or recommendation
6. What could make it wrong
7. Suggested next action
8. Supporting concept paths

Use a shorter answer when the question is simple, but retain the distinction
between fact and inference.

## Failure behavior

Say that the brain lacks enough evidence when it does. Ask one focused question
or recommend a memory update instead of fabricating context.
