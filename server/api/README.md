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
| `MEDIA_BACKEND` | `local` | `local` 或 `minio` |
| `MEDIA_LOCAL_ROOT` | `./data/media` | local 存储根目录 |
| `MINIO_*` | 占位 | `MEDIA_BACKEND=minio` 时使用 |

## 启动

```bash
cd server/api && source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 主要接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/health` | 存活 |
| GET | `/ready` | 就绪（探测 DB；Redis 降级为 degraded） |
| GET | `/metrics` | Prometheus 文本指标（`annoforge_up`、预标注 job 按 status） |
| POST | `/api/v1/auth/register` | 注册 |
| POST | `/api/v1/auth/login` | 登录 → JWT |
| GET | `/api/v1/auth/me` | 当前用户 |
| PATCH | `/api/v1/auth/me` | 更新 display_name |
| POST | `/api/v1/auth/me/password` | 修改密码（需当前密码） |
| POST/GET | `/api/v1/projects` | 创建/列表 |
| GET | `/api/v1/projects/{id}` | 详情 |
| GET | `/api/v1/projects/{id}/stats` | 进度统计（按状态 / 指派人） |
| PATCH | `/api/v1/projects/{id}` | 更新状态（归档等；admin） |
| DELETE | `/api/v1/projects/{id}` | 硬删项目及子资源（admin；审计 `project.delete`） |
| GET/POST | `/api/v1/projects/{id}/members` | 成员列表 / 添加（admin） |
| PATCH/DELETE | `/api/v1/projects/{id}/members/{user_id}` | 改角色 / 移除（admin） |
| GET/PUT | `/api/v1/projects/{id}/label-schema` | 标签体系（PUT 需 admin） |
| POST | `/api/v1/projects/{id}/media/upload` | 上传媒体并建任务（≥ annotator） |
| GET | `/api/v1/tasks/{id}/media` | 读取任务媒体字节（项目成员） |
| POST/GET | `/api/v1/projects/{id}/tasks` | 创建/列表任务（`?status=`、`?assignee_id=` / `me`） |
| GET | `/api/v1/me/tasks` | 当前用户被指派的任务 |
| PATCH | `/api/v1/tasks/{id}` | 更新 status 和/或 `assignee_id`（指派需 admin） |
| GET | `/api/v1/projects/{id}/export/annotations` | 导出项目标注 JSON |
| GET | `/api/v1/projects/{id}/export/coco` | 导出 COCO JSON |
| GET | `/api/v1/projects/{id}/export/yolo` | 导出 YOLO labels JSON |
| GET | `/api/v1/projects/{id}/export/yolo.zip` | 导出 YOLO labels ZIP |
| GET | `/api/v1/projects/{id}/export/voc.zip` | 导出 Pascal VOC Annotations ZIP |
| GET | `/api/v1/projects/{id}/export/preferences` | 导出 LLM 偏好 pair/rank JSON |
| GET/PATCH | `/api/v1/tasks/{id}` | 详情 / 更新状态 |
| GET/PUT | `/api/v1/tasks/{id}/annotations` | 读/写标注（PUT 带 `version`） |
| GET | `/api/v1/tasks/{id}/annotation-revisions` | 标注修订历史（最新优先） |
| POST | `/api/v1/tasks/{id}/annotation-revisions/{rid}/restore` | 回滚到指定修订（body: `{version}`） |
| POST | `/api/v1/tasks/{id}/annotations/accept-prelabel` | 接受预标注候选 |
| POST | `/api/v1/projects/{id}/prelabel-jobs` | 创建预标注 Job（Celery；worker 嵌入 media `image_b64`） |
| GET | `/api/v1/prelabel-jobs/{id}` | 查询 Job |
| POST | `/api/v1/prelabel-jobs/{id}/retry` | 重试 |
| GET | `/api/v1/ml/models` | 代理 ML `/v1/models`（需登录） |
| WS | `/api/v1/ws?token=` | 订阅项目事件（`subscribe` + `project_id`） |

角色：`viewer` < `annotator` < `admin`。写路径（标注、上传、预标注、状态）需 ≥ annotator。

预标注依赖 `server/ml`（默认 `ANNOFORGE_ML_BASE_URL=http://127.0.0.1:8001`）。本地可用 `ANNOFORGE_CELERY_EAGER=true` 同步执行；生产设 `false` 并启动 worker：

```bash
cd server/api && source .venv/bin/activate
celery -A workers.celery_app.celery_app worker -l info
```

## 迁移（Alembic）

```bash
# 生成（开发）
alembic revision --autogenerate -m "init"
# 升级
alembic upgrade head
```

开发默认可用 `DB_AUTO_CREATE=true` 跳过手工迁移。

## OpenAPI 归档

字段级快照：`docs/02-需求与设计/openapi/annoforge-api.v1.json`（与 ML 一并导出）：

```bash
# 仓库根
server/api/.venv/bin/python server/api/scripts/export_openapi.py
```

## 测试

```bash
cd server/api && source .venv/bin/activate
pytest -q                 # 单元 + 集成
pytest -q tests/unit      # 仅单元（见 docs/05-测试/单元测试说明.md）
```
