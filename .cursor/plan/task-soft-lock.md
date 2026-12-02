# task-soft-lock Implementation Plan

> **OpenSpec:** `openspec/changes/task-soft-lock/`

**Goal:** F-COL-02 soft exclusive task lock (TTL).

## Files

- `server/api/app/db/models/task.py` + alembic
- `server/api/app/services/task_lock_service.py`
- `server/api/app/api/routes/tasks.py` (or locks.py)
- `server/api/tests/test_task_lock.py`
- `web/src/api/locks.ts` + AnnotatorPage

## Steps

- [x] API TDD
- [x] Web wire
- [x] verify; archive; push
