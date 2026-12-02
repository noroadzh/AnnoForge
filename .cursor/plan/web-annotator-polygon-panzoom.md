# web-annotator-polygon-panzoom Implementation Plan

> **OpenSpec change:** `openspec/changes/web-annotator-polygon-panzoom/`  
> **For agentic workers:** REQUIRED SUB-SKILL: subagent-driven-development or executing-plans.

**Goal:** Polygon draw/edit/persist + pan/zoom/fit on the image annotator; bbox unchanged.

**Architecture:** Extend Fabric `CanvasController` tool modes; widen serializer; Annotator tool Radio + Fit. Image-space payloads only.

**Tech Stack:** Existing Fabric.js + React annotator.

## Global Constraints

- `web/` only
- Polygon payload `{ points: [[x,y],...] }` ≥3
- Zoom clamp ~0.1–8; Fit does not mutate annotations
- Verify: `cd web && npm test && npm run build`

## File map

| Path | Role |
|------|------|
| `web/src/types/annotation.ts` | PolygonPayload + union |
| `web/src/features/annotation/ShapeSerializer.ts` | polygon ser/de |
| `web/src/features/annotation/ShapeSerializer.test.ts` | tests |
| `web/src/features/annotation/CanvasController.ts` | tools + viewport |
| `web/src/features/annotation/viewport.ts` (optional) | zoom clamp / fit math |
| `web/src/pages/AnnotatorPage.tsx` | tool UI + Fit |
| `web/README.md` | document tools |

---

### Task 1: Serializer (TDD)

- [x] PolygonPayload helpers + fromApi/toPut
- [x] Tests green

### Task 2: Canvas

- [x] Polygon + pan/zoom/fit + bbox preserved
- [x] Helper tests

### Task 3: UI + verify

- [x] Annotator Radio + Fit
- [x] `npm test` + `npm run build`

### Task 4: Docs + checkboxes

- [x] README; tick tasks

## Spec coverage

| Capability | Tasks |
|------------|-------|
| `web-annotator-bbox` | 1–3 |
