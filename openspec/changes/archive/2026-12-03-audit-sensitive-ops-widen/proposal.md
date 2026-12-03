# Proposal

## Why

F-AUTH-03 仅覆盖导出/归档/删项目；派工、质检状态与修订恢复同属敏感操作。

## What Changes

- 审计：`task.assign`、`task.status`（含 accepted/rejected）、`annotation.restore`
- **Out of scope：** 前端审计 UI 大改、SSO、密码变更审计（可选下一刀）

## Capabilities

### Modified Capabilities
- `audit-log`：扩展敏感操作集合

## Impact
- `server/api` task_service + 测试
