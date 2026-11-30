# AnnoForge Agent 工作流与 Rules 落地计划

> **For agentic workers:** 本文是已批准设计的可执行清单。实现时按任务勾选；勿擅自脚手架业务代码。

**Goal:** 串联 Cursor Plan × Superpowers × OpenSpec，并用 AGENTS.md + `.cursor/rules` 固化技术栈与目录约定。

**Architecture:** 分层职责——OpenSpec 管「做什么/验收」，`.cursor/plan/` 管「怎么落代码」，Superpowers 管思考与验证节奏。Python 后端全部在 `server/`（`api` + `ml`），前端在 `web/`。

**Tech Stack:** React 18/19 + TS + Zustand + Fabric.js + Ant Design | FastAPI + PostgreSQL + Redis + Celery + MinIO | ML 独立 FastAPI 于 `server/ml/`

## Global Constraints

- 前端只在 `web/`；Python 后端只在 `server/`（含 `api/`、`ml/`）
- 状态：Zustand；画布：Fabric.js；UI：Ant Design
- 主 API：FastAPI；队列：Celery；对象存储：MinIO；DB：PostgreSQL；缓存：Redis
- 执行类 plan 正文只写 `.cursor/plan/`；OpenSpec 产物只写 `openspec/`
- 不擅自 `openspec init`；需用户明确同意
- 本次不写业务代码、不装依赖、不写 docker-compose 实装

---

## 已批准设计摘要

### 仓库布局

```
AnnoForge/
├── AGENTS.md
├── web/
├── server/
│   ├── api/          # 主 FastAPI + Celery worker 入口
│   ├── ml/           # 预标注 FastAPI
│   └── README.md
├── openspec/         # 用户同意 init 后生成
└── .cursor/
    ├── plan/
    └── rules/
```

### 开发主链路

1. Superpowers brainstorming → 设计获批  
2. OpenSpec propose → `openspec/changes/<name>/`  
3. writing-plans → `.cursor/plan/<name>.md`（链回 OpenSpec change）  
4. OpenSpec apply + TDD/subagent-driven → 改 `web/` / `server/`  
5. OpenSpec archive（+ sync specs）  

跳过条件：单文件、无接口/行为/数据模型变更的小修可跳过 OpenSpec。跨 `web`/`server`、API、标注能力必须走完整链路。

### Rules 清单

| 文件 | 作用域 |
|------|--------|
| `workflow-openspec-superpowers.mdc` | alwaysApply |
| `architecture.mdc` | alwaysApply |
| `web-frontend.mdc` | `web/**` |
| `server-api.mdc` | `server/api/**` |
| `server-ml.mdc` | `server/ml/**` |

---

## Tasks

### Task 1: 目录占位与 server README

**Files:**
- Create: `web/.gitkeep`
- Create: `server/api/.gitkeep`
- Create: `server/ml/.gitkeep`
- Create: `server/README.md`（说明 api/ml 职责与调用关系）

- [x] 确认 `.cursor/plan/`、`.cursor/rules/`、`web/`、`server/{api,ml}/` 存在
- [x] 写入 `server/README.md`
- [x] 占位 `.gitkeep`（若目录需被 git 跟踪）

### Task 2: AGENTS.md

**Files:**
- Create: `AGENTS.md`

- [x] 写产品一句话、目录地图、技术硬约束
- [x] 写开发主链路摘要与跳过条件
- [x] 索引 rules / openspec / `.cursor/plan/`
- [x] 保持精炼，细节指向 rules

### Task 3: Cursor rules

**Files:**
- Create: `.cursor/rules/workflow-openspec-superpowers.mdc`
- Create: `.cursor/rules/architecture.mdc`
- Create: `.cursor/rules/web-frontend.mdc`
- Create: `.cursor/rules/server-api.mdc`
- Create: `.cursor/rules/server-ml.mdc`

- [x] 每条含正确 YAML frontmatter（description / globs 或 alwaysApply）
- [x] 内容可执行、尽量精短；含正反例或明确禁止项
- [x] workflow rule 写清产物落点与触发口令

### Task 4: OpenSpec 初始化（可选门闩）

- [x] 仅当用户明确同意后执行 `openspec init`
- [x] 初始化后在 `AGENTS.md` 补一句「本仓库已启用 OpenSpec」

### Task 5: 自检

- [x] 路径与设计一致：无顶层 `ml-service/`
- [x] 无业务脚手架、无密钥、无擅自 commit
- [x] 对照本 plan 勾选完成项

---

## 验收标准

1. Agent 打开仓库能从 `AGENTS.md` 读到架构与主链路  
2. 编辑 `web/**` / `server/api/**` / `server/ml/**` 时对应 rule 可命中  
3. always-apply rules 约束目录与工作流  
4. `.cursor/plan/20261130-agent-workflow-rules.md` 与实装一致  
