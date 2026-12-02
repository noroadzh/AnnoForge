# Design

## Context

Existing export is `GET /projects/{id}/export/annotations` in `server/api/app/api/routes/export.py`, assembling tasks + raw annotation payloads. Settings Export tab (`web/src/pages/ProjectSettingsPage.tsx`) downloads that via `web/src/api/export.ts`. Annotation payloads already use `{x,y,w,h}` for bbox and `{points:[[x,y],…]}` for polygon. Label schema lives per project. See proposal.md for motivation; see delta specs for requirements.

## Goals / Non-Goals

**Goals:**

- Server-side COCO conversion behind a dedicated route
- Stable mapping for bbox + polygon; skip bad rows
- Settings UI second download button without changing JSON export

**Non-Goals:**

- Client-side-only COCO conversion
- Query-param format switch on the existing annotations route
- Image zip / width-height probing / RLE masks / VOC / YOLO txt

## Decisions

1. **New route `…/export/coco` (not `?format=`)**  
   Keeps current JSON contract untouched; clear Content-Disposition naming later if needed. Alternative rejected: format query (risk of breaking clients / mixed content types).

2. **Pure converter + thin route**  
   Put mapping in `server/api/app/services/coco_export.py` (pure functions over task/annotation DTOs or plain dicts); route loads tasks like today’s export and calls converter. Enables unit tests without HTTP. Alternative: inline in route (harder to test).

3. **Categories: schema first, else scan label_id**  
   Matches operator expectation when schema is configured; still works for ad-hoc labels.

4. **width/height = 0**  
   Avoid MinIO/image decode in this slice; COCO consumers often tolerate 0 when only boxes/polygons matter.

5. **Export all sources/statuses**  
   Same spirit as raw JSON export; filtering can be a later query param.

6. **Frontend: extend `export.ts` + Settings button**  
   Reuse `downloadJson`; add `fetchCocoExport` / `cocoFilename`.

## Risks / Trade-offs

- [width/height=0] → Some tools warn; mitigate later with media metadata if needed.
- [Large projects: N+1 task loads] → Same pattern as current export; accept for M1 scale; batch later if needed.
- [label_id ↔ category id int mapping] → Export-local sequential ints; document that ids are not stable across re-exports if schema order changes — prefer schema order when present.

## Migration Plan

- Deploy api + web together; no DB migration.
- Rollback: remove route/button; existing JSON export unaffected.

## Open Questions

- None for this slice.
