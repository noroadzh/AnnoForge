# Proposal

## Why

切片 B 已能人工画框保存，但无法触发预标注、接受模型候选，也不能消费已有的项目 WebSocket 事件。需要补齐联调闭环（切片 C）。

## What Changes

- 标注页：对当前任务创建 `prelabel-jobs`（默认模型 `mock-detect`），展示 Job 状态/进度
- Job 完成后刷新标注；候选（`source=model` / `status=candidate`）在画布上可区分；「Accept prelabel」调用 accept-prelabel
- 登录后订阅项目 WS（`/api/v1/ws?token=`），对 `prelabel.done` / `annotation.updated` 做轻量提示并在当前任务上触发刷新
- Vitest：prelabel API/store 与 WS 消息解析单测；Vite 代理支持 WebSocket

## Capabilities

### New Capabilities

- `web-prelabel-ui`: 浏览器侧触发预标注、查看进度并接受候选
- `web-realtime-ui`: 浏览器侧订阅项目事件并提示/刷新

### Modified Capabilities

- （无后端契约变更）

## Impact

- **In scope:** `web/` only
- **Out of scope:** 真实模型、polygon、读媒体 API、成员 UI、全量协作 OT
