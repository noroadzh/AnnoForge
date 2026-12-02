# AnnoForge — Agent Guide

多模态数据标注平台（图像 / 视频 / 文本 / 音频 / LLM 偏好），前后端分离，可扩展 AI 预标注。

**一句话栈：** 前端 React + TypeScript + Fabric.js；后端 FastAPI + PostgreSQL + Redis + MinIO（Python 全部在 `server/`）。

本仓库已启用 OpenSpec（`openspec/`）。

## 目录地图

| 路径 | 职责 |
|------|------|
| `web/` | React 前端（标注 UI、画布、协作） |
| `server/api/` | 主 FastAPI：任务、标注、用户、项目、WebSocket；Celery worker |
| `server/ml/` | 预标注 FastAPI：YOLO / SAM / LLM 等推理（由 api 经 HTTP/队列调用） |
| `openspec/` | 规格与变更（proposal / design / specs / tasks） |
| `.cursor/plan/` | 可执行实现计划正文 |
| `.cursor/rules/` | Cursor Agent 持久规则 |
| `.cursor/agents/` | 项目子 Agent（按域委派） |

禁止：前端代码进 `server/`；Python 服务进 `web/`；顶层再建独立 `ml-service/`。

## 技术硬约束

**前端 `web/`**

- React 18/19 + TypeScript
- 状态：Zustand
- 画布：Fabric.js（框、多边形、分割、缩放等）
- UI：Ant Design
- 实时协作：WebSocket；大图：Web Workers

**后端 `server/`**

- `api/`：FastAPI + PostgreSQL + Redis + Celery + MinIO
- `ml/`：独立 FastAPI 推理服务，不承载业务 CRUD
- 部署演进：Docker Compose → Kubernetes；Nginx 反代 + 静态资源

细节见 `.cursor/rules/web-frontend.mdc`、`server-api.mdc`、`server-ml.mdc`。

## 开发主链路（Plan × Superpowers × OpenSpec）

```text
brainstorming → OpenSpec propose → writing-plans（.cursor/plan）
 → OpenSpec apply（+ TDD）→ archive（+ sync specs）
```

| 阶段 | 工具 | 产出 |
|------|------|------|
| 探索澄清 | Superpowers brainstorming / OpenSpec explore | 对话决策（需用户确认后再往下） |
| 变更提案 | OpenSpec propose | `openspec/changes/<name>/` |
| 可执行计划 | writing-plans | `.cursor/plan/<name>.md`（文首链回 OpenSpec；含文件路径与 TDD 步骤） |
| 实现 | OpenSpec apply + TDD / subagent-driven | `web/`、`server/` |
| 收尾 | OpenSpec archive | 合并进 `openspec/specs/` |

**前端与后端均强制完整链路**，禁止跳过 brainstorm / propose / `.cursor/plan` 直接写代码。  
**禁止**「只用 OpenSpec、不写 Cursor Plan」或「口头 TODO 代替 plan」。  
**可跳过 OpenSpec：** 仅限单文件且无接口/行为/模型变更的小修（仍建议极短 plan）。

口令：`探索` → explore/brainstorm；`提案` → propose；`写计划` → writing-plans / `.cursor/plan/`；`实现` → apply；`归档` → archive。

完整约定见 `.cursor/rules/workflow-openspec-superpowers.mdc`。  
人读说明见 [`docs/03-交付实施/开发工作流-OpenSpec-Superpowers.md`](docs/03-交付实施/开发工作流-OpenSpec-Superpowers.md)。

## 项目子 Agent（`.cursor/agents/`）

主 Agent 可按域委派；也可用 `/name` 显式调用（如 `/verifier`、`/api-backend`）。各文件正文含中文角色说明。

| Subagent | 中文说明 | 何时用 |
|----------|----------|--------|
| `api-backend` | 主 API 后端专家 | `server/api`：FastAPI / Celery / DB / MinIO / 测试 |
| `web-frontend` | 前端专家 | `web/`：React + Fabric + Ant Design + WS/Workers |
| `ml-prelabel` | 预标注 ML 专家 | `server/ml`：推理服务与 api↔ml 契约 |
| `openspec-planner` | 规划专家（只读） | OpenSpec 提案与 `.cursor/plan`，不写业务代码 |
| `verifier` | 验收专家（只读） | 实现后跑测、health、核对勾选是否属实 |

并行示例：同时改 API 与前端时，分别委派 `api-backend` 与 `web-frontend`，再用 `verifier` 收口。

## Agent 索引

- 架构与目录：`.cursor/rules/architecture.mdc`
- 工作流：`.cursor/rules/workflow-openspec-superpowers.mdc`
- 当前/历史执行计划：`.cursor/plan/`
- 项目子 Agent：`.cursor/agents/`
- OpenSpec CLI：在仓库根使用 `openspec …`
- 文档清单：`docs/00-文档清单.md`
