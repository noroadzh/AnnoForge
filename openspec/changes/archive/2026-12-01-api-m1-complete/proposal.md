# Proposal

## Why

主 API 已有认证与任务标注骨架，但缺少 M1 闭环所需的标签体系、任务状态、接受预标注与媒体登记/上传，无法支撑真实标注工作台。

## What Changes

- 项目标签体系 LabelSchema（GET/PUT）
- 任务状态更新与按 status 筛选
- 接受预标注候选（candidate → human/draft）
- 媒体上传：默认本地目录；可配置 MinIO（测试用 local）

**In scope:** `server/api/`  
**Out of scope:** WebSocket、导出、真实 YOLO、成员邀请 UI、web/

## Capabilities

### New Capabilities

- `label-schema`: 项目标签定义读写
- `media-upload`: 媒体上传/登记并关联任务字段
- `task-workflow`: 任务状态变更与筛选
- `accept-prelabel`: 接受模型候选标注

### Modified Capabilities

- （无强制改既有主规格条文；行为增量用新 capability）

## Impact

- 新表 `label_schemas`；可选依赖 `minio`
- 新路由若干；Alembic 迁移
