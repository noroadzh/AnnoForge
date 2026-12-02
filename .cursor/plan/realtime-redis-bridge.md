# realtime-redis-bridge

> **OpenSpec:** `openspec/changes/realtime-redis-bridge/`

**Goal:** M2 WS progress works with separate Celery worker via Redis pub/sub.

## Files

- `server/api/app/realtime/bus.py` (new)
- `server/api/app/main.py`
- `server/api/workers/tasks_prelabel.py`
- `server/api/app/services/task_service.py`
- `server/api/tests/unit/test_realtime_bus.py`

## Steps

- [x] bus + tests
- [x] wire emitters + lifespan
- [x] archive + commit
