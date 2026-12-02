# Proposal: web-batch-media-upload

## Why

F-PRJ-02 expects batch media import. The UI only uploads one image at a time via the existing single-file API.

## What Changes

- Project page Upload supports `multiple`
- Client helper uploads files sequentially through existing `POST …/media/upload`
- Partial failures reported; successful tasks kept; list refreshed after the batch

## Capabilities

- `web-media-upload` (MODIFIED): multi-file upload UX on project detail

## Out of Scope

- New bulk/zip API
- Video/audio batch
- Concurrent upload tuning / resume

## Success Criteria

1. Selecting N images creates up to N tasks
2. One failure does not abort remaining files; summary surfaces failures
3. `cd web && npm test && npm run build` pass
