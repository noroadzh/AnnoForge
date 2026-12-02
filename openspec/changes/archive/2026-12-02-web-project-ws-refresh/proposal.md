# Proposal: web-project-ws-refresh

## Why

F-COL-01: Project detail does not subscribe to WS; prelabel progress mid-job is not broadcast.

## What Changes

- Worker broadcasts `prelabel.progress` after each task
- ProjectDetail uses `useProjectSocket` to refresh task list on prelabel.done / annotation.updated
- Annotator markFromEvent handles progress

## Out of Scope

- OT/locks; presence cursors
