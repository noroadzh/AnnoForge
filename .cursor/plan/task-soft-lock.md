# task-soft-lock 实现计划

> **OpenSpec：** `openspec/changes/task-soft-lock/`

**目标：** F-COL-02 软独占任务锁（TTL）。

## 文件

- `server/api/app/db/models/task.py` + alembic
- `server/api/app/services/task_lock_service.py`
- `server/api/app/api/routes/tasks.py` (or locks.py)
- `server/api/tests/test_task_lock.py`
- `web/src/api/locks.ts` + AnnotatorPage

## 步骤

- [x] API TDD
- [x] Web 接入
- [x] 验证；归档；推送