# Tasks

## 1. ML yolo-detect adapter

- [x] 1.1 Add failing unit tests for stub YOLO (`image_b64` → size-based bbox; missing b64 error)
- [x] 1.2 Implement `YoloDetectAdapter`, register in registry; optional `[yolo]` extra + weights path
- [x] 1.3 Extend ML infer/models tests; `cd server/ml && pytest`

## 2. API worker + models proxy

- [x] 2.1 Worker: MediaService read → `extra.image_b64` + size cap; fail job on errors (TDD)
- [x] 2.2 Add `GET /api/v1/ml/models` proxy + tests
- [x] 2.3 `cd server/api && pytest` (prelabel + ml models related)

## 3. Web model select + retry

- [x] 3.1 API client for ml models + `retryPrelabelJob`; store/UI Select + Retry (TDD)
- [x] 3.2 Wire AnnotatorPage; `cd web && npm test && npm run build`

## 4. Docs / plan checkboxes

- [x] 4.1 Update `server/ml/README.md` (and API README if needed); tick OpenSpec + plan tasks

## Workflow follow-up

- Archive `ml-yolo-prelabel` after implementation
- Sync delta specs into `openspec/specs/`
