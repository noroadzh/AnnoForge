# Proposal: coco-image-dimensions

## Why

COCO export hard-codes image `width`/`height` to 0; many consumers need real sizes.

## What Changes

- Probe PNG/JPEG dims on media upload and zip import → `meta_json.width/height`
- `build_coco_document` reads those (else 0)
- Unit tests

## Non-Goals

- Video dims; backfill existing tasks; Pillow dependency
