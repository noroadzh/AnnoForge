# coco-export-segmentation 实现计划

> **OpenSpec:** `openspec/changes/coco-export-segmentation/`

**目标：** COCO 导出包含 `ann_type: segmentation`（与 polygon 相同）。

## 文件

- `server/api/app/services/coco_export.py`
- `server/api/tests/unit/test_coco_export.py`
- `openspec/specs/annotation-export/spec.md`

## 步骤

- [x] segmentation 的失败测试
- [x] 实现映射；通过
- [x] Archive + push