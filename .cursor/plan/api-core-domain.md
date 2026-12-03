# api-core-domain 实现计划

> **OpenSpec:** `openspec/changes/api-core-domain/`  
> 复选框唯一来源：OpenSpec `tasks.md`

**目标：** 在 `server/api` 上实现 JWT 鉴权 + Project/Task/Annotation CRUD（SQLAlchemy）。

**技术栈：** FastAPI, SQLAlchemy 2 async, Alembic, aiosqlite (tests), JWT, passlib

## 全局约束

- 范围：仅 `server/api/`
- 无 Celery/ml/MinIO I/O/WebSocket
- Annotation PUT 使用乐观锁 `version`

## 任务

见 `openspec/changes/api-core-domain/tasks.md`。