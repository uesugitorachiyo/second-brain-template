# Memory Lifecycle

```text
captured -> candidate -> verified -> canonical -> stale -> archived
```

## Captured

Raw material in `inbox/`. It is not canonical and may be wrong.

## Candidate

An extracted memory proposed for promotion. Keep it in `working/` or present it
as a review checklist. Candidate is a repository workflow state, not an OKF
`status` value.

## Verified

A human or process confirmed the concept against its source. Record the event
in the OKF `verified` field.

## Canonical

The concept lives in `brain/`. Use `status: draft` when it remains incomplete
or under review and `status: stable` when ready for normal consumption.

## Stale

The current date has reached `stale_after`, or evidence shows that the concept
may no longer be current. Stale concepts remain visible but should not silently
drive advice.

## Archived

Use `status: deprecated` inside the bundle when links or history must remain
valid. Move non-canonical working material to `archive/` when it no longer
needs to participate in retrieval.
