# Design: web-batch-media-upload

## Context

`uploadProjectMedia` and `POST /projects/{id}/media/upload` already create one task per file. Ant Upload currently uses single-file `beforeUpload`.

## Goals / Non-Goals

**Goals:** Multi-select images; sequential reuse of existing API; clear partial-failure UX.

**Non-Goals:** New server endpoint, zip, concurrency pool, non-image modalities.

## Decisions

1. Enable `multiple` on project Upload; label “Upload images”.
2. `uploadProjectMediaBatch(projectId, files)` loops `uploadProjectMedia` sequentially; collects `{ ok: Task[], failed: { name, message }[] }`.
3. On completion: toast success count; if failures, error toast listing filenames; then `loadForProject` (keeps status filter).
4. Keep `beforeUpload` returning `false` to prevent Ant auto-upload; handle FileList in one shot when user selects files.
5. No server changes.

## Risks

- [Long batches block UI] → loading flag on button; sequential is acceptable for M1

## Migration

- Frontend-only

## Open Questions

- None
