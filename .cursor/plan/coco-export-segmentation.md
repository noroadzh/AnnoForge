# coco-export-segmentation

> **OpenSpec:** `openspec/changes/coco-export-segmentation/`

**Goal:** COCO export includes `ann_type: segmentation` (same as polygon).

## Files

- `server/api/app/services/coco_export.py`
- `server/api/tests/unit/test_coco_export.py`
- `openspec/specs/annotation-export/spec.md`

## Steps

- [x] Failing test for segmentation
- [x] Implement mapping; pass
- [x] Archive + push
