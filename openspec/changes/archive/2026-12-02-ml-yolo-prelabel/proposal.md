# Proposal: ml-yolo-prelabel

## Why

M2 calls for Mock **and** YOLO. Today only `mock-detect` exists; the Celery worker passes `media_key` as a string and never loads bytes, so adapters cannot see the image. Closing this gap needs ML adapter work, API media→infer plumbing, and a web model picker.

## What Changes

- Register `yolo-detect` on `server/ml` (ultralytics when `YOLO_WEIGHTS` is set; otherwise stub that decodes `image_b64` and emits a size-based bbox).
- Prelabel worker reads media via `MediaService`, embeds `extra.image_b64` (size cap), then calls `/v1/infer`.
- API exposes `GET /api/v1/ml/models` proxying ML `/v1/models`.
- Annotator: model Select, run with selected model, show job error + Retry on failure.

## Capabilities

- `ml-infer` (MODIFIED): YOLO adapter + b64 input contract
- `prelabel-jobs` (MODIFIED): media bytes embedding, fail semantics, models proxy
- `web-prelabel-ui` (MODIFIED): model selection + retry UX

## Out of Scope

- SAM / segmentation
- MinIO presigned URL for ML (follow-up)
- Polygon / pan-zoom
- Forced GPU weights in Compose
- Full Job management page

## Success Criteria

1. `yolo-detect` listed via ML and API proxy
2. Stub path with real image bytes yields bbox ≠ mock fixed box
3. Worker infer payload includes `extra.image_b64`
4. Web can choose mock/yolo and retry failed jobs
5. Tests green without ultralytics installed
