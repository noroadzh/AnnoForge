# Design

## Context

Mirror `accept_prelabel`. Candidates are `status=candidate` (typically `source=model`).

## Goals / Non-Goals

**Goals:** Hard-delete matching candidates; bump version; UI discard-all.

**Non-Goals:** Soft `rejected` status; WS broadcast parity (accept also skips).

## Decisions

1. Hard-delete via relationship remove (delete-orphan) — cleaner than rejected rows.
2. Reuse same request shape as accept (`annotation_ids` optional).
3. Annotator button next to Accept.

## Risks / Trade-offs

- [Irreversible discard] → Accept exists for keep path; discard is intentional.

## Open Questions

- None.
