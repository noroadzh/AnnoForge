# AnnoForge API (`server/api`)

主 FastAPI 服务：健康检查 + JWT 认证 + Project / Task / Annotation。

## 要求

- Python ≥ 3.11

## 安装

```bash
cd server/api
uv venv .venv && source .venv/bin/activate
uv pip install -e ".[dev]"
```

## 配置

环境变量前缀 `ANNOFORGE_`：

| 变量 | 默认 | 说明 |
|------|------|------|
| `DATABASE_URL` | `sqlite+aiosqlite:///./data/annoforge.db` | 生产建议 `postgresql+asyncpg://...` |
| `DB_AUTO_CREATE` | `true` | 启动时 `create_all`（开发）；生产建议 `false` + Alembic |
| `JWT_SECRET` | dev 占位 | **生产必须修改** |
| `MINIO_*` | 占位 | 本阶段不实际上传 |

## 启动

```bash
cd server/api && source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 主要接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/health` | 存活 |
| POST | `/api/v1/auth/register` | 注册 |
| POST | `/api/v1/auth/login` | 登录 → JWT |
| GET | `/api/v1/auth/me` | 当前用户 |
| POST/GET | `/api/v1/projects` | 创建/列表 |
| GET | `/api/v1/projects/{id}` | 详情 |
| POST/GET | `/api/v1/projects/{id}/tasks` | 创建/列表任务 |
| GET | `/api/v1/tasks/{id}` | 任务详情 |
| GET/PUT | `/api/v1/tasks/{id}/annotations` | 读/写标注（PUT 带 `version`） |

## 迁移（Alembic）

```bash
# 生成（开发）
alembic revision --autogenerate -m "init"
# 升级
alembic upgrade head
```

开发默认可用 `DB_AUTO_CREATE=true` 跳过手工迁移。

## 测试

```bash
cd server/api && source .venv/bin/activate && pytest -q
```
