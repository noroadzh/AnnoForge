# scaffold-server-api 实现计划

> **OpenSpec 变更：** `openspec/changes/scaffold-server-api/`  
> **面向代理工作者：** 使用 OpenSpec apply / subagent-driven-development。勾选状态以 OpenSpec `tasks.md` 为唯一真相源。

**目标：** 添加生命周期 `docs/` 目录树，并在 `server/api` 中提供带 `/health` 的可运行 FastAPI 骨架。

**架构：** FastAPI 应用位于 `server/api/app/`，含 routes/core/services/repositories；health 仅作存活探测。文档为清单 + 各目录 README。

**技术栈：** FastAPI、uvicorn、pydantic-settings、pytest、httpx

## 全局约束

- 范围：仅 `docs/`、`server/api/` — 不含 `web/`、`server/ml/`、Docker Compose、真实基础设施客户端
- Settings 可定义 Postgres/Redis/MinIO/Celery URL 占位，但 `/health` 不使用

## 任务（镜像 OpenSpec）

见 `openspec/changes/scaffold-server-api/tasks.md`。