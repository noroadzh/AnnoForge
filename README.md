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

已落地：文档、`server/api` 核心域（认证 / Project / Task / Annotation）、预标注 Job（Celery）与 `server/ml` Mock 推理。`web/` 尚未实现。

### 启动主 API

```bash
cd server/api
uv venv .venv && source .venv/bin/activate
uv pip install -e ".[dev]"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- 健康检查：`GET /health`
- 注册/登录：`POST /api/v1/auth/register` · `POST /api/v1/auth/login`
- 默认 SQLite：`./data/annoforge.db`（`ANNOFORGE_DATABASE_URL` 可切 Postgres）

详见 [`server/api/README.md`](./server/api/README.md)。

## 贡献约定

功能变更走 OpenSpec + `.cursor/plan/`；细节见 [`AGENTS.md`](./AGENTS.md)。
