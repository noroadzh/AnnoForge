# Proposal: coco-export-segmentation

## Why

Segment tool saves `ann_type: segmentation` with the same polygon `points` payload (ADR 0005), but COCO export only maps `polygon`, so segment annotations are silently dropped.

## What Changes

- Treat `segmentation` like `polygon` in `build_coco_document`
- Update OpenSpec `annotation-export` requirement + unit tests

## Non-Goals

- Pixel masks, YOLO export, image width/height persistence

## Capabilities

- Modified: `annotation-export`
