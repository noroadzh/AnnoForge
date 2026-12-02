# Tasks

## 1. Decode Worker + facade

- [x] 1.1 Add `web/src/workers/imageDecode.worker.ts` and `web/src/features/annotation/imageDecode.ts` with request/response protocol; add unit tests for facade error/fallback behavior (mock Worker); verify FAIL then PASS with `cd web && npm test`

## 2. Backdrop wiring

- [x] 2.1 Extend backdrop resolve to expose task-media `Blob` when available (`imageUrl.ts` + tests)
- [x] 2.2 Extend `CanvasController.setBackgroundImage` to accept `string | ImageBitmap`; wire AnnotatorPage: Worker decode for blob, URL otherwise, fallback on failure; optionally `fitToView` after set
- [x] 2.3 Verify `cd web && npm test && npm run build`

## 3. Plan sync

- [x] 3.1 Ensure `.cursor/plan/web-image-decode-worker.md` matches; tick OpenSpec checkboxes when done

## Workflow follow-up

- Archive + sync specs after implementation
- Commit/push only when user asks
