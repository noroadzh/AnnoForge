# media-zip-import Implementation Plan

> **OpenSpec:** `openspec/changes/media-zip-import/`

**Goal:** F-PRJ-02 server zip batch import.

## Files

- `server/api/app/services/zip_import.py` (or media_service method)
- `server/api/app/api/routes/media.py`
- `server/api/app/api/schemas/media.py`
- `server/api/tests/test_media_zip.py`
- `web/` thin upload optional

## Steps

- [x] TDD API zip import
- [x] Implement
- [x] Web button
- [x] verify; archive; push
