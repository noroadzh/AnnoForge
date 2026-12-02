# Design: ml-sam-segment

## Context

YOLO path established: `image_b64` → adapter → candidates. Polygon annotator exists. Design leaves mask vs polygon open; this slice chooses **polygon** for stub SAM output.

## Goals / Non-Goals

**Goals:** `sam-segment` adapter (stub+optional real hook); models metadata `mode`; web fallback updated.

**Non-Goals:** Mask UI, point prompts, mandatory ultralytics/segment-anything install in CI.

## Decisions

1. Adapter name `sam-segment`; modalities `{image}`.
2. Require `extra.image_b64`; raise `ValueError` → infer 400.
3. Stub: decode size → quadrilateral inset (~10% margins) as `ann_type: polygon`, `points: [[x,y],…]` (4 points); `label_id: "sam"`.
4. Real mode gated on `SAM_WEIGHTS` + optional `.[sam]` (segment-anything or ultralytics-sam); if unavailable, stay stub. Real path may be thin/stub-equivalent in v1 if dependency heavy — prefer documented hook + stub tests in CI.
5. Registry lists `mode: stub|real` like YOLO.
6. Web: add to `FALLBACK_PRELABEL_MODELS`; Annotator Select already loads models API.
7. No worker/API route changes.

## Risks

- [Real SAM deps huge] → CI stub-only; optional extra
- [Polygon approx ≠ true mask] → documented; mask later

## Migration

- Additive model registration

## Open Questions

- None
