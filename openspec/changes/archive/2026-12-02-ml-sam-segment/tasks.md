# Tasks

## 1. ML sam-segment adapter

- [x] 1.1 Failing unit tests: stub polygon from image_b64; missing b64 error
- [x] 1.2 Implement `SamSegmentAdapter`, register; optional `[sam]` hook
- [x] 1.3 Infer/models API tests; `cd server/ml && pytest`

## 2. Web fallback

- [x] 2.1 Add `sam-segment` to `FALLBACK_PRELABEL_MODELS` (+ test if any)
- [x] 2.2 `cd web && npm test && npm run build`

## 3. Docs

- [x] 3.1 Update `server/ml/README.md`; tick OpenSpec + plan

## Workflow follow-up

- Archive after implementation; sync specs
