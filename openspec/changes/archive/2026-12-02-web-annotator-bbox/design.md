# Design

## Context

See `proposal.md` — Why. Slice A shell exists (`web/` auth + project/task nav). Backend `GET/PUT /tasks/{id}/annotations` with `version` already implemented. No media download API yet.

## Goals / Non-Goals

**Goals:**
- Task annotator route with Fabric bbox draw/select/delete
- Serializer Fabric ↔ annotation DTO (`ann_type: bbox`, payload `{x,y,w,h}`)
- Explicit save + 409 handling; load on enter

**Non-Goals:**
- Server media GET; polygon; pan/zoom; auto-save debounce; prelabel/WS; label-schema fetch

## Decisions

1. **Route** `/projects/:projectId/tasks/:taskId` linked from project task table.  
2. **Fabric.js** via `fabric` package; wrap in `features/annotation/CanvasController` + `ShapeSerializer` (align detailed design).  
3. **Image URL resolution:** if `media_key` matches `^https?://`, use it; else default placeholder + override field in side panel.  
4. **Save:** button triggers PUT `{ version, items }` where items map from canvas; include `label_id`, `ann_type: "bbox"`, `status: "draft"`.  
5. **409:** Ant message + Reload button that re-fetches annotations and rebuilds canvas.  
6. **label_id:** free-text “current label” in side panel (no schema API).

## Risks / Trade-offs

- [Placeholder image ≠ real media] → Document; media API later  
- [Full replace PUT loses unsaved peer edits] → 409 + reload mitigates  
- [Fabric v6 API churn] → Pin version; isolate in controller

## Migration Plan

- Frontend-only; no DB migration

## Open Questions

- None for this slice (defaults locked to recommended)
