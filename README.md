# AnnoForge

多模态数据标注平台：图像 / 视频 / 文本 / 音频 / LLM 偏好，前后端分离，可扩展 AI 预标注。

**栈：** 前端 React + TypeScript + Fabric.js；后端 FastAPI + PostgreSQL + Redis + MinIO。

## 仓库结构

| 路径 | 说明 |
|------|------|
| `web/` | React 前端（标注 UI、画布、协作） |
| `server/api/` | 主 FastAPI：任务、标注、用户、项目、WebSocket；Celery |
| `server/ml/` | 预标注 FastAPI（YOLO / SAM / LLM 等），由 api 调用 |
| `docs/` | 生命周期文档（售前、需求、交付、运维、测试、ADR） |
| `openspec/` | 规格与变更管理 |
| `AGENTS.md` | Agent / 开发工作流说明 |

Python 后端全部在 `server/`，前端全部在 `web/`。文档索引见 [`docs/00-文档清单.md`](./docs/00-文档清单.md)。

## 技术选型

| 层 | 技术 |
|----|------|
| 前端 | React 18/19、TypeScript、Zustand、Fabric.js、Ant Design、WebSocket、Web Workers |
| 主服务 | FastAPI、PostgreSQL、Redis、Celery、MinIO |
| 预标注 | `server/ml/` 独立 FastAPI |
| 部署 | Docker Compose → Kubernetes；Nginx |

## 开发状态

已落地：文档；`server/api` 后端 handoff（认证、项目成员/角色、标签体系、任务/标注、媒体、预标注 Job、导出、`/ready`、WebSocket）与 `server/ml` Mock + Docker Compose。`web/` 与真实 YOLO/SAM 尚未实现。

### Docker Compose（推荐联调）

```bash
docker compose up --build
```

- API：`http://localhost:8000`（`/health` · `/ready`）
- ML：`http://localhost:8001`
- Postgres / Redis / MinIO / Celery worker 一并拉起

### 本地仅启主 API

```bash
cd server/api
uv venv .venv && source .venv/bin/activate
uv pip install -e ".[dev]"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- 健康 / 就绪：`GET /health` · `GET /ready`
- 注册/登录：`POST /api/v1/auth/register` · `POST /api/v1/auth/login`
- 默认 SQLite：`./data/annoforge.db`（`ANNOFORGE_DATABASE_URL` 可切 Postgres）

详见 [`server/api/README.md`](./server/api/README.md)。

## 贡献约定

功能变更走 OpenSpec + `.cursor/plan/`；细节见 [`AGENTS.md`](./AGENTS.md)。
