# Design

## Decisions
在 `TaskService.update` / `restore_annotation_revision` 成功后调用 `AuditService.record`。
action 名：`task.assign`、`task.status`、`annotation.restore`。

## Non-Goals
改审计列表 API；全量字段级变更 diff。
