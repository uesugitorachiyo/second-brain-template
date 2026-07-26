# Workflow: Review Candidates

## Purpose

Approve, edit, reject, or defer proposed memories without allowing unreviewed
content to influence canonical recall.

## Preconditions

- The candidate set and source captures are identified.
- The reviewer is authorized for the affected knowledge.
- Restricted information has not been placed in the repository.

## Procedure

1. List candidate files or proposed changes in scope.
2. Compare each candidate with relevant canonical concepts.
3. Identify duplicates, contradictions, stale knowledge, and missing sources.
4. Verify the required approver using `PILOT.md`.
5. Present a short numbered review table:

   | # | Candidate | Basis | Target | Sensitivity | Recommendation |
   | --- | --- | --- | --- | --- | --- |

6. Accept responses such as:

   ```text
   Approve 1, 2, and 4.
   Edit 3 to limit its scope to weekly client updates.
   Reject 5 because it was speculation.
   Defer 6 until the project manager confirms it.
   ```

7. Apply approved items through `workflows/promote-memory.md`.
8. Keep edited or deferred items outside `brain/`.
9. Remove or archive rejected candidates only when explicitly authorized.
10. Report promoted concepts, remaining candidates, and validation results.

## Approval rules

- Do not treat silence as approval.
- Do not treat repository access as approval authority.
- Do not add `verified: human:<id>` unless that person actually confirmed the
  content.
- Do not approve a model inference on behalf of the affected owner.
- Mechanical links, index entries, and formatting may be updated
  automatically after concept approval.

## Search boundary

Default search and advice use `brain/` only. Candidate review may inspect
`working/candidates/` explicitly, but candidate content must be labeled
non-canonical in every response.
