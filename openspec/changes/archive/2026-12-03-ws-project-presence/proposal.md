# Proposal

## Why

SRS 协作叙事含在线状态；现有仅有 soft lock 与 `task.lock`，项目页看不到谁在线。

## What Changes

- WebSocket 订阅项目后广播 `presence.update`（在线用户 id/email 去重列表）
- 项目详情 / 标注页展示 Online 条
- **Out of scope：** 共享光标、OT、跨进程 Redis 在线表（本进程 hub 即可；多 API 副本后续再加）

## Capabilities

### New Capabilities
- （无）

### Modified Capabilities
- `realtime-events`：增加 presence.update
- `web-realtime-ui`：展示项目在线用户

## Impact
- `server/api` hub + ws；`web/` ProjectDetail + Annotator
