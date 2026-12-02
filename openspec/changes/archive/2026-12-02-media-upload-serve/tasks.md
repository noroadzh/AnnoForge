# Tasks

## 1. Backend media fetch

- [x] 1.1 Add `MediaService.read_bytes` (local + minio) with unit test for local path
- [x] 1.2 Add `GET /api/v1/tasks/{task_id}/media` route + API tests (ok / 403 / 404); verify pass

## 2. Frontend upload + annotator load

- [x] 2.1 Add `web/src/api/media.ts` upload + fetch helpers; Vitest for image URL resolution helper
- [x] 2.2 ProjectDetail upload control; Annotator uses authenticated media blob URL; verify `npm test` + `npm run build`

## 3. Docs / plan

- [x] 3.1 Update `server/api/README.md` + `web/README.md`; ensure `.cursor/plan/media-upload-serve.md` exists; tick OpenSpec tasks

## Workflow follow-up

- Archive `media-upload-serve` after implementation
- Sync specs into `openspec/specs/`
