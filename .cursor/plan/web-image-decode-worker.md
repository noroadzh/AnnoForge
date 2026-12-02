# web-image-decode-worker Implementation Plan

> **OpenSpec change:** `openspec/changes/web-image-decode-worker/`  
> **For agentic workers:** REQUIRED SUB-SKILL: subagent-driven-development or executing-plans.

**Goal:** Decode task-media backdrop bytes in a Web Worker via `createImageBitmap`, then set Fabric background from the transferred `ImageBitmap` (F-IMG-04).

**Architecture:** Main-thread auth fetch → Worker decode → transfer bitmap → canvas draw → FabricImage; URL override stays on `fromURL`; failures fall back.

**Tech Stack:** Vite module Worker, Fabric 7, Vitest.

## Global Constraints

- `web/` only; no `server/`
- No downsample/tiles; no Worker-side authenticated fetch
- Verify: `cd web && npm test && npm run build`

## File map

| Path | Role |
|------|------|
| `web/src/workers/imageDecode.worker.ts` | `createImageBitmap` Worker |
| `web/src/features/annotation/imageDecode.ts` | Facade + protocol |
| `web/src/features/annotation/imageDecode.test.ts` | Unit tests (mock Worker) |
| `web/src/features/annotation/imageUrl.ts` | Expose blob for task-media |
| `web/src/features/annotation/CanvasController.ts` | `string \| ImageBitmap` background |
| `web/src/pages/AnnotatorPage.tsx` | Wire decode + fallback + fit |

---

### Task 1: Worker + facade (TDD)

- [x] Tests + worker + `decodeImageBitmap`

### Task 2: Backdrop path

- [x] Blob on BackdropHandle; CanvasController bitmap→canvas; AnnotatorPage wiring
- [x] `npm test` 46 passed; `npm run build` OK (worker chunk emitted)

### Task 3: Checkboxes

- [x] OpenSpec + this plan ticked

## Spec coverage

| Capability | Tasks |
|------------|-------|
| `web-annotator-bbox` | 1–2 |
