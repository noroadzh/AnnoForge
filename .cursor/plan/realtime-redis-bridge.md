# realtime-redis-bridge 实现计划

> **OpenSpec：** `openspec/changes/realtime-redis-bridge/`

**目标：** M2 WS 进度在独立 Celery worker 下经 Redis pub/sub 正常工作。

## 文件

- `server/api/app/realtime/bus.py` (new)
- `server/api/app/main.py`
- `server/api/workers/tasks_prelabel.py`
- `server/api/app/services/task_service.py`
- `server/api/tests/unit/test_realtime_bus.py`

## 步骤

- [x] 总线 + 测试
- [x] 接入发射器 + lifespan
- [x] 归档 + 提交