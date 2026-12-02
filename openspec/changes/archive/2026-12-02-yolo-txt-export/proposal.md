# Proposal: yolo-txt-export

## Why

F-PRJ-04 staged formats beyond JSON/COCO; training pipelines often need YOLO darknet txt.

## What

- `build_yolo_export` → `{classes: [...], images: [{file_name, width, height, lines: ["cls cx cy w h"]}]}`
- Image + bbox only; skip if no positive width/height
- `GET …/export/yolo` + audit `export.yolo` + Settings download

## Non-Goals

- polygon/segmentation YOLO; zip of many files (single JSON package is fine for v1)
