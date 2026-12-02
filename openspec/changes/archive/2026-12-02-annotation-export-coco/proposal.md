# Proposal

## Why

SRS F-PRJ-04 要求 COCO 格式导出；当前仅有 AnnoForge 自有 JSON 导出，下游训练/评测工具无法直接消费。bbox 与 polygon 标注已就绪，是补齐 COCO 的合适时机。

## What Changes

- 新增 `GET /projects/{project_id}/export/coco`，服务端将 image 任务标注转为 COCO JSON（categories / images / annotations）
- Settings Export 页增加 **Download COCO JSON**，复用现有下载助手
- 现有 `/export/annotations` 行为不变

## Capabilities

### New Capabilities

- （无）

### Modified Capabilities

- `annotation-export`: 增加 COCO 格式导出端点与几何映射要求
- `web-export-ui`: 增加从设置页下载 COCO JSON 的控件

## Impact

- **In scope:** `server/api/`（路由 + 转换服务 + 测试）、`web/`（export API 客户端 + Settings Export 按钮）
- **Out of scope:** `server/ml/`；VOC/YOLO txt；打包图片 zip；mask RLE；宽高元数据探测；过滤 source/status；审计日志
