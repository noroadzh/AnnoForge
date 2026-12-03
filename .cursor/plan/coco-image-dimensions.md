# coco-image-dimensions 实现计划

> **OpenSpec:** `openspec/changes/coco-image-dimensions/`  
> **面向 Agent 执行者：** 必选子技能：subagent-driven-development 或 executing-plans。步骤使用复选框（`- [ ]`）语法以便跟踪。

**目标：** 上传/zip 导入时探测 PNG/JPEG 尺寸写入 `meta_json`，COCO 导出使用真实 `width`/`height`。

## 步骤

- [x] `image_dims.py` + 单元测试
- [x] 媒体 upload/zip `meta_json`；`coco_export`
- [x] 归档 + commit