# AnnoForge

多模态数据标注平台：图像 / 视频 / 文本 / 音频 / LLM 偏好，前后端分离，可扩展 AI 预标注。

**栈：** 前端 React + TypeScript + Fabric.js；后端 FastAPI + PostgreSQL + Redis + MinIO。

## 仓库结构

| 路径 | 说明 |
|------|------|
| `web/` | React 前端（标注 UI、画布、协作） |
| `server/api/` | 主 FastAPI：任务、标注、用户、项目、WebSocket；Celery |
| `server/ml/` | 预标注 FastAPI（YOLO / SAM / LLM 等），由 api 调用 |
| `openspec/` | 规格与变更管理 |
| `AGENTS.md` | Agent / 开发工作流说明 |

Python 后端全部在 `server/`，前端全部在 `web/`。

## 技术选型

| 层 | 技术 |
|----|------|
| 前端 | React 18/19、TypeScript、Zustand、Fabric.js、Ant Design、WebSocket、Web Workers |
| 主服务 | FastAPI、PostgreSQL、Redis、Celery、MinIO |
| 预标注 | `server/ml/` 独立 FastAPI |
| 部署 | Docker Compose → Kubernetes；Nginx |

## 开发状态

当前为脚手架与约定阶段（目录、OpenSpec、Agent rules）。业务代码尚未落地。

本地开发与启动方式将在 `web/`、`server/` 初始化后补充。

## 贡献约定

功能变更走 OpenSpec + `.cursor/plan/`；细节见 [`AGENTS.md`](./AGENTS.md)。
