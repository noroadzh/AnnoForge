# Proposal: collab-lock-list-force

## Why

Soft lock exists on the annotator only. Project task lists lack occupancy badges, and admins cannot force-release a stuck lock (studio-depth slice 4).

## What Changes

- `DELETE /tasks/{id}/lock?force=true` for project admins clears another user's lock and emits `task.lock`
- Project task table shows lock holder; admin can Force unlock
- Annotator reacts when its held lock is force-released (read-only + notice)
- Keep ADR 0007 (no OT)

## Capabilities

### Modified Capabilities

- `task-lock`: admin force release
- `web-realtime-ui` (or project nav): list lock badges + force UX

## Impact

- **In scope:** `server/api` lock service/route/tests; `web/` locks API, ProjectDetailPage, AnnotatorPage
- **Out of scope:** OT, cursor sharing, My Tasks force (badge optional)
