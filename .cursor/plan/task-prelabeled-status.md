# task-prelabeled-status Implementation Plan

> **OpenSpec:** `openspec/changes/task-prelabeled-status/`

**Goal:** F-PRJ-03 — `prelabeled` status after successful prelabel + filter.

## Files

- `server/api/app/services/task_service.py`
- `server/api/workers/tasks_prelabel.py`
- `server/api/tests/test_prelabel.py` (+ filter test)
- `web/src/types/task.ts`

## Steps

- [x] Fail test expecting prelabeled after job
- [x] Implement ALLOWED + worker
- [x] Web constant
- [x] Verify; archive; commit/push
