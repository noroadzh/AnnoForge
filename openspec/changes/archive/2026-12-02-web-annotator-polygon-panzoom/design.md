# Design: web-annotator-polygon-panzoom

## Context

`CanvasController` only draws Fabric `Rect`. `ShapeSerializer` drops non-bbox. Design payload for polygon is `{ points: [[x,y],...] }` in image space.

## Goals / Non-Goals

**Goals:** Polygon CRUD on canvas + pan/zoom/fit; keep bbox; image-space payloads.

**Non-Goals:** Mask, SAM, server validation, tiles/workers.

## Decisions

1. **Tools:** `bbox | polygon | select | pan` on AnnotatorPage Radio (replace draw/select-only).
2. **Polygon UX:** click to add vertex; ≥3 points + double-click or Enter closes; Esc clears draft; closed shape uses Fabric `Polygon`.
3. **Payload:** `PolygonPayload = { points: [number, number][] }`; reject/skip <3 points on export.
4. **Types:** widen `AnnotationDto.payload` to `BBoxPayload | PolygonPayload`; `ann_type` `"bbox" | "polygon"`.
5. **Viewport:** Fabric zoom/pan via `setZoom` / `relativePan` or `viewportTransform`; Fit scales image into current element size; zoom clamped (e.g. 0.1–8).
6. **Coordinates:** annotations always in image/scene space; viewport changes do not rewrite payload.
7. **Candidates:** polygon uses same orange dashed style as candidate bboxes.
8. **Tests:** serializer round-trip; helpers for zoom clamp / min points; extend ShapeSerializer tests.

## Risks

- [Fabric version API differences] → follow existing Fabric v6 imports (`fabric` package already in use)
- [Pan vs draw conflict] → exclusive tool modes

## Migration

- Frontend-only; existing bbox annotations remain valid

## Open Questions

- None
