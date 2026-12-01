# Proposal

## Why

AnnoForge 已有目录与 Agent 约定，但缺少可运行的主 API 骨架与项目文档树，无法开始联调与后续业务迭代。现在需要落地 `docs/` 文档体系和 `server/api` 最小可运行 FastAPI 服务。

## What Changes

- 新建 `docs/` 文档树（售前、需求设计、交付、运维、测试、ADR）及 `00-文档清单.md`
- 在 `server/api/` 搭建 FastAPI 应用骨架：settings、分层目录、`GET /health`、依赖清单、README、健康检查测试
- Postgres / Redis / MinIO / Celery 仅配置占位，本变更不真实连接外部服务

**In scope:** `docs/`、`server/api/`  
**Out of scope:** `web/`、`server/ml/`、Docker Compose、业务 CRUD、鉴权、真实基础设施连接

## Capabilities

### New Capabilities

- `api-health`: 主 API 进程健康检查端点与可启动应用骨架
- `project-docs`: 仓库级生命周期文档目录与清单

### Modified Capabilities

- （无）

## Impact

- 新增 Python 依赖（FastAPI、uvicorn、pydantic-settings、pytest 等）于 `server/api/`
- 对外暴露 `GET /health`（本地开发）
- README / AGENTS 可链到 `docs/`；不破坏现有 OpenSpec / rules
