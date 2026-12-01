# Proposal

## Why

主 API 仅有 `/health` 骨架，无法支撑标注业务。需要落地认证与项目/任务/标注核心域，作为 M1 服务切片。

## What Changes

- 增加 SQLAlchemy + Alembic 持久化（Postgres 目标；开发/测试可用 SQLite）
- 用户注册/登录与 JWT；`GET /api/v1/me`
- Project / Task / Annotation CRUD；标注保存带 version 乐观锁
- MinIO 仅 settings 占位；任务媒体以 `media_key` 登记（不强制真实对象存储）
- 分层：routes → services → repositories；pytest 覆盖主路径

**In scope:** `server/api/`  
**Out of scope:** `web/`、`server/ml/`、Celery、WebSocket、真实 MinIO 上传、成员多角色细粒度（创建者即管理员即可）

## Capabilities

### New Capabilities

- `user-auth`: 注册、登录、JWT 鉴权与当前用户
- `project-workspace`: 项目创建/列表/详情（归属当前用户）
- `task-annotation`: 任务与标注读写及版本冲突处理

### Modified Capabilities

- （无；`api-health` 行为不变）

## Impact

- 新增依赖：sqlalchemy、alembic、aiosqlite、asyncpg、python-jose、passlib/bcrypt、python-multipart（如需）
- 新 REST 前缀 `/api/v1`
- 测试使用独立 SQLite 库
