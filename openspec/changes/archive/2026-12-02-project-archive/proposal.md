# Proposal

## Why

F-PRJ-01 要求管理员可归档项目；`status` 字段已有但无 PATCH/列表过滤/UI。

## What Changes

- Admin `PATCH /projects/{id}` 设置 `status=archived|active`
- 默认列表排除 archived（`?status=archived` 可查）
- Settings 页 Archive 按钮（admin）

## Capabilities

### New Capabilities

- （无）

### Modified Capabilities

- `project-workspace`: 归档与默认列表过滤
- `web-project-nav`: 设置页归档入口

## Impact

- **In scope:** `server/api/`、`web/`
- **Out of scope:** 硬删、媒体清理、审计、阻断已归档写入（后续）
