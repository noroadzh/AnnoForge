# Design: web-task-status-filter

## Context

API `TaskService.ALLOWED_STATUSES` = `ready | in_progress | submitted | accepted | rejected`. List filter and PATCH already exist. Web `listTasks` / `ProjectDetailPage` ignore them.

## Goals / Non-Goals

**Goals:** Filter + inline status edit on project task list.

**Non-Goals:** Batch edit, new APIs, status machine beyond server validation.

## Decisions

1. Filter Select: value `""` = all (no query); otherwise pass status string.
2. Status column: Ant `Select` with the five statuses; onChange → PATCH → replace item in store (or reload list).
3. Shared constant `TASK_STATUSES` in `web/src/types/task.ts` (or next to API).
4. Prefer in-place store update after successful PATCH to avoid flicker; on failure show toast and keep old value (controlled Select from row data).
5. No server changes.

## Risks

- [Stale list after filter change while editing] → reload on filter change clears selection context (acceptable)

## Migration

- Frontend-only

## Open Questions

- None
