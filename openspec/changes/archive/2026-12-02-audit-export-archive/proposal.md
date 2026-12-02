# Proposal

## Why

F-AUTH-03 要求敏感操作审计；导出与归档已落地但无审计记录。

## What Changes

- `audit_events` 表 + 插入服务
- JSON/COCO 导出与项目归档写入审计事件
- v1 不提供列表 API

## Capabilities

### New Capabilities

- `audit-log`: 追加写敏感操作事件

### Modified Capabilities

- （无行为契约变更于 export/archive 之外）

## Impact

- **In scope:** `server/api/`
- **Out of scope:** 审计查询 UI、删改审计、登录审计
