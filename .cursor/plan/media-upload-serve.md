# media-upload-serve Implementation Plan

> **OpenSpec change:** `openspec/changes/media-upload-serve/`  
> **For agentic workers:** REQUIRED SUB-SKILL: subagent-driven-development or executing-plans.

**Goal:** Authenticated task media download + project upload UI + annotator loads stored media.

**Architecture:** Extend `MediaService` with read; new GET route under tasks/media; web Upload on project detail; annotator fetches media with Bearer → blob URL.

**Tech Stack:** Existing FastAPI/Starlette responses; Ant Upload; fetch + object URLs.

## Global Constraints

- Touch `server/api` + `web` only as scoped
- Prefer streaming; local backend for tests
- Verify: `cd server/api && pytest -q` (relevant) and `cd web && npm test && npm run build`

## File map

| Path | Role |
|------|------|
| `server/api/app/services/media_service.py` | `read_bytes` |
| `server/api/app/api/routes/media.py` or tasks | GET media |
| `server/api/tests/...` | auth/missing/ok |
| `web/src/api/media.ts` | upload + getMediaBlobUrl |
| `web/src/features/annotation/imageUrl.ts` | resolution order |
| `web/src/pages/ProjectDetailPage.tsx` | Upload |
| `web/src/pages/AnnotatorPage.tsx` | blob backdrop |

---

### Task 1: Backend read

- [x] TDD `read_bytes` local
- [x] Route + API tests 200/403/404

### Task 2: Frontend

- [x] media API helpers + resolution tests
- [x] Upload UI + annotator blob load + revoke

### Task 3: Docs

- [x] README notes; OpenSpec checkboxes

## Spec coverage

| Capability | Tasks |
|------------|-------|
| `task-media-access` | 1 |
| `web-media-upload` | 2 |
| `web-annotator-bbox` (modified) | 2 |
