# Proposal

## Why

标注画布目前依赖占位图或外链 URL；上传接口已有但前端未接，也缺少带鉴权的读图通道，无法用本地/MinIO 媒体完成真实标注闭环。

## What Changes

- 后端：`GET /api/v1/tasks/{task_id}/media` — 项目成员可读；local 流式返回文件，MinIO 返回对象流（或等价可读响应）
- 前端项目页：图片上传（复用已有 `POST .../media/upload`）创建任务
- 标注页：非 `http(s)` 的 `media_key` 经带 token 的 media GET 拉成 blob URL 作为画布背景；失败回退 placeholder
- API/单元测试覆盖读媒体鉴权与缺失；前端 Vitest 覆盖 URL 解析/blob helper

## Capabilities

### New Capabilities

- `task-media-access`: 鉴权读取任务关联媒体字节
- `web-media-upload`: 浏览器上传媒体并进入任务列表/标注

### Modified Capabilities

- `web-annotator-bbox`: 图源解析优先走任务 media 端点（行为增强，delta 修改读图场景）

## Impact

- **In scope:** `server/api/`（media 读路径 + MediaService open/read）、`web/`（上传 UI、annotator 加载）
- **Out of scope:** 预签名外链产品化、视频流、缩略图、CDN、删除媒体
