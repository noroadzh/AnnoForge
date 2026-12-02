# Proposal: ml-sam-segment

## Why

F-ML-04 calls for SAM alongside YOLO. Only mock + yolo-detect exist. The canvas now supports polygons, so a SAM-shaped adapter that emits polygon candidates can land end-to-end without mask UI.

## What Changes

- Register `sam-segment` on `server/ml` (stub by default; optional real weights later)
- Stub requires `image_b64`, returns one size-based polygon candidate
- Web fallback model list includes `sam-segment`; live list comes from `/ml/models`

## Capabilities

- `ml-infer` (MODIFIED): SAM adapter + polygon candidates
- `web-prelabel-ui` (MODIFIED): fallback models include sam-segment

## Out of Scope

- Mask RLE rendering
- Point-prompt UI
- Required GPU/weights in Compose
- API worker changes (already sends image_b64)

## Success Criteria

1. `sam-segment` listed on ML models (and API proxy)
2. Stub infer with image bytes yields polygon ≠ mock bbox
3. Missing `image_b64` → clear 400
4. Web fallback includes `sam-segment`
5. `server/ml` pytest + `web` npm test/build pass
