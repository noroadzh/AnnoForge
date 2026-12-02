# Design

## Context

See `proposal.md` — Why. Upload API already exists (`POST /projects/{id}/media/upload`). Local/MinIO store via `MediaService.store_bytes`. Annotator currently uses `resolveImageUrl` + placeholder.

## Goals / Non-Goals

**Goals:**
- Authenticated GET task media
- Project page upload UI
- Annotator loads stored media via blob URL

**Non-Goals:**
- Presigned public URLs as primary path; video/audio players; media delete/GC

## Decisions

1. **Endpoint** `GET /api/v1/tasks/{task_id}/media` — `get_accessible` (viewer+); stream with `FileResponse`/`StreamingResponse`; set `Content-Type` from task meta when present else sniff/`application/octet-stream`.
2. **MediaService.open_bytes(key)** (or `read_bytes`) for local path and Minio `get_object`.
3. **Frontend upload** on `ProjectDetailPage`: Ant `Upload` → FormData to existing upload route; refresh task list.
4. **Annotator image load** helper `loadTaskImageUrl(task)`: override → http media_key → fetch `/tasks/{id}/media` with Bearer → `URL.createObjectURL` → revoke on unmount; else placeholder.
5. **Tests:** API forbidden/not found/ok; frontend unit test for resolution order / createObjectURL mock.

## Risks / Trade-offs

- [Large files in memory] → stream responses; upload already reads full body (existing)  
- [Fabric + blob URL] → revoke on dispose to avoid leaks  
- [MinIO in unit tests] → prefer local backend in API tests

## Migration Plan

- Additive API; no DB migration

## Open Questions

- None
