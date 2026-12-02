# Design: ml-yolo-prelabel

## Context

Mock adapter ignores media. Worker sends `media_uri = media_key` only. Web hardcodes `mock-detect`. Approved approach **B**: worker embeds image bytes; optional ultralytics; stub for CI; presign deferred.

## Goals / Non-Goals

**Goals:** YOLO-shaped E2E with real bytes; stub without GPU; models proxy; web model select + retry.

**Non-Goals:** SAM, presign, polygon, Compose GPU, Job admin page.

## Decisions

1. **Media path:** Worker uses existing `MediaService` read → base64 → `inputs[].extra.image_b64`; keep `media_uri` as `media_key` for debug.
2. **Size cap:** Default **16 MiB** decoded bytes; oversize or read failure → job `failed` with `error`.
3. **Adapter:** `YoloDetectAdapter` name `yolo-detect`. Missing `image_b64` → clear error (prefer HTTP 400 with detail for that request). Real mode when `YOLO_WEIGHTS` set and ultralytics importable; else stub.
4. **Stub bbox:** Decode image (Pillow/stdlib), produce one centered inset bbox from width/height — **not** mock’s `{x:10,y:10,w:100,h:80}`.
5. **Optional dep:** `server/ml` extra `[yolo]` installs ultralytics; CI stays stub.
6. **Models metadata:** List entries may include `mode: "real"|"stub"` for yolo-detect.
7. **API proxy:** `GET /api/v1/ml/models` requires auth; httpx to `{ml_base_url}/v1/models`; ML down → error. Create/get/retry job APIs unchanged.
8. **Web:** Fetch models (fallback `mock-detect` + `yolo-detect`); Select + Run; on `failed` show `error` + Retry via existing `POST /prelabel-jobs/{id}/retry`.
9. **WS:** Keep `prelabel.done` on success.

## Risks / Trade-offs

- [Large base64 payloads] → Mitigate with 16 MiB cap; presign later
- [Stub ≠ production YOLO] → Document mode; real path gated on env
- [ML unreachable] → Job fail + models fallback on web

## Migration

- Frontend-only UX change; no DB migration
- Deploy: no ultralytics required; set `YOLO_WEIGHTS` when ready

## Open Questions

- None for this slice
