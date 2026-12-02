# prelabel-fail-ws Implementation Plan

> **OpenSpec:** `openspec/changes/prelabel-fail-ws/`

**Goal:** Broadcast prelabel.done failed events (F-COL-01 polish).

## Files

- `server/api/workers/tasks_prelabel.py`
- `server/api/tests/test_prelabel.py`

## Steps

- [x] Fail path broadcast + assert in media-missing test
- [x] verify; archive; commit/push
