# Proposal: web-segment-polygon

## Why

SRS F-IMG-02 needs segmentation labeling. Product default: polygon approximation (not pixel masks).

## What Changes

- Annotator tool `segmentation` reuses polygon drawing; persists `ann_type: segmentation` with points payload
- Load/edit/save round-trip for segmentation shapes
- Short ADR recording the polygon-approx decision
- Label/settings copy noting segment = polygon approx

## Out of Scope

- Pixel masks / RLE; SAM mask rasterization beyond existing polygon stubs
