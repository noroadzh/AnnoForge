# Proposal

## Why

切片 A 已能导航到任务，但仍无法在浏览器里画框并与标注 API 同步。需要交付图像 bbox 工作台，作为后续预标注/协作的基础。

## What Changes

- 任务标注页：Fabric.js 画布，绘制/选中/删除 bbox，侧栏当前 `label_id`
- 图源：任务 `media_key` 若为 URL 则使用，否则占位图 + 可粘贴 Image URL 覆盖（本切片不加读媒体 API）
- `GET/PUT /api/v1/tasks/{id}/annotations`：加载与显式保存；409 version conflict → 提示 Reload
- `annotationStore` + Fabric 封装（Controller / Serializer）；Vitest 覆盖序列化与 store

## Capabilities

### New Capabilities

- `web-annotator-bbox`: 浏览器侧图像矩形框标注与版本化保存

### Modified Capabilities

- （无 — 不改后端标注契约；消费既有 `task-annotation`）

## Impact

- **In scope:** `web/`（路由、画布、store、测试、README）
- **Out of scope:** `server/`；polygon；pan/zoom；媒体上传/读图 API；label-schema UI；预标注；WebSocket
