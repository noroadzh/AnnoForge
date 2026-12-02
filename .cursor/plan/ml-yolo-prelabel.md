# ml-yolo-prelabel Implementation Plan

> **OpenSpec change:** `openspec/changes/ml-yolo-prelabel/`  
> **For agentic workers:** REQUIRED SUB-SKILL: subagent-driven-development or executing-plans.

**Goal:** End-to-end YOLO-shaped prelabel: media bytes → ML `yolo-detect` (real or stub) → candidates; web model select + retry.

**Architecture:** Worker reads media via MediaService, embeds `extra.image_b64` (16 MiB cap), posts to ML. Adapter uses ultralytics when `YOLO_WEIGHTS` set; else stub size-based bbox. API proxies `/ml/models`. Web Select + Retry.

**Tech Stack:** Existing FastAPI/Celery/MinIO-or-local media, ML adapters, React/Zustand/Ant.

## Global Constraints

- Touch `server/ml`, `server/api`, `web/` only as listed
- No SAM, presign, polygon, Compose GPU mandate
- CI must pass without ultralytics
- Verify:
  - `cd server/ml && pytest`
  - `cd server/api && pytest` (at least prelabel + ml models)
  - `cd web && npm test && npm run build`

## File map

| Path | Role |
|------|------|
| `server/ml/app/adapters/yolo.py` | YoloDetectAdapter |
| `server/ml/app/adapters/registry.py` | register yolo |
| `server/ml/pyproject.toml` | optional `[yolo]` |
| `server/ml/tests/unit/test_yolo_adapter.py` | stub unit tests |
| `server/ml/tests/test_infer.py` | infer/models coverage |
| `server/api/workers/tasks_prelabel.py` | read media → b64 |
| `server/api/app/api/routes/ml_models.py` (or similar) | GET `/ml/models` |
| `server/api/app/api/router.py` | include router |
| `server/api/tests/test_ml_models.py` | proxy tests |
| `server/api/tests/test_prelabel.py` | worker/b64 behavior |
| `web/src/api/mlModels.ts` | list models |
| `web/src/api/prelabel.ts` | retry helper |
| `web/src/stores/prelabelStore.ts` | model + retry |
| `web/src/pages/AnnotatorPage.tsx` | Select / Retry UI |
| matching `*.test.ts` | Vitest |

---

### Task 1: ML adapter (TDD)

- [x] Failing tests: stub with tiny PNG/JPEG b64 → bbox depends on size; no b64 → error
- [x] Implement adapter + registry; stub default
- [x] Optional `[yolo]` + weights branch (untested in CI if heavy)
- [x] `pytest` green in `server/ml`

### Task 2: API worker + proxy (TDD)

- [x] Worker embeds `image_b64`; size/read failures → job failed
- [x] `GET /api/v1/ml/models` proxy
- [x] API pytest green for touched tests

### Task 3: Web UI (TDD)

- [x] Models client + fallback; create job with selected model; retry API
- [x] Annotator Select + error + Retry
- [x] `npm test` + `npm run build`

### Task 4: Docs + checkboxes

- [x] README notes; tick OpenSpec tasks

## Spec coverage

| Capability | Tasks |
|------------|-------|
| `ml-infer` | 1 |
| `prelabel-jobs` | 2 |
| `web-prelabel-ui` | 3 |
