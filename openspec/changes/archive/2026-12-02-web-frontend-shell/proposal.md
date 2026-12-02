# Proposal

## Why

后端 handoff 已可联调，但 `web/` 仅有占位，无法完成注册登录与项目/任务导航。需要先交付前端切片 A，作为后续标注画布的稳定壳。

## What Changes

- 在 `web/` 脚手架：Vite + React + TypeScript + Ant Design + Zustand + React Router
- 登录 / 注册页；JWT 持久化与受保护路由
- 项目列表 / 新建；项目详情含任务列表 / 新建任务（modality + media_key，无上传）
- Dev proxy：`/api` → `server/api`（`:8000`）
- Vitest 覆盖 http/auth 辅助与关键 store 逻辑

## Capabilities

### New Capabilities

- `web-auth-ui`: 浏览器侧注册、登录、会话保持与退出
- `web-project-nav`: 登录后的项目列表/详情与任务列表创建导航

### Modified Capabilities

- （无 — 不改后端 API 需求；仅消费既有 `user-auth` / `project-workspace` / `task-workflow` 行为）

## Impact

- **In scope:** `web/` 全部；根/文档中前端启动说明
- **Out of scope:** `server/api`、`server/ml` 行为变更；Fabric 画布；媒体上传 UI；成员/导出/预标注/WebSocket UI；E2E 全量
