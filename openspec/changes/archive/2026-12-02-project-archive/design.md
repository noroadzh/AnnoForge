# Design

## Context

`Project.status` defaults to `active`. No update API.

## Goals / Non-Goals

**Goals:** Soft archive via status; hide from default list; admin UI.

**Non-Goals:** `archived_at`, hard delete, write locks on archived.

## Decisions

1. Reuse `status` string allowlist `active|archived`.
2. `list_mine(include_archived=False)` filters unless query asks archived.
3. GET by id still works for archived.

## Risks / Trade-offs

- [Archived still writable] → Accept for this slice; lock later if needed.

## Open Questions

- None.
