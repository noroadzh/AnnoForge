# Proposal: web-task-status-filter

## Why

Task list triage needs status filter and inline status updates. The API already supports `GET …/tasks?status=` and `PATCH /tasks/{id}`; the web UI does not.

## What Changes

- `listTasks` accepts optional status query; `updateTaskStatus` calls PATCH
- `taskStore` loads with filter and updates a task’s status in place
- Project detail: status filter Select + Status column Select

## Capabilities

- `web-project-nav` (MODIFIED): task list filter and status edit UX

## Out of Scope

- Batch status updates
- Workflow state-machine validation beyond API allowed set
- Backend API changes
- Job management page

## Success Criteria

1. Filter `ready` requests `?status=ready`; “All” omits the query
2. Inline change to `submitted` updates the row (API error → toast)
3. `cd web && npm test && npm run build` pass
