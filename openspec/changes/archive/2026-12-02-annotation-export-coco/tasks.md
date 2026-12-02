# Tasks

## 1. COCO converter (server/api)

- [x] 1.1 Add failing unit tests for bbox/polygon mapping, category resolution, skip invalid/non-image in `server/api/tests/unit/test_coco_export.py`; verify FAIL
- [x] 1.2 Implement `server/api/app/services/coco_export.py` (`build_coco_document` or equivalent); verify unit tests PASS

## 2. COCO export route

- [x] 2.1 Add failing API test(s) for `GET /api/v1/projects/{id}/export/coco` (happy path + empty + auth) under `server/api/tests/`; verify FAIL
- [x] 2.2 Wire route in `server/api/app/api/routes/export.py` (load tasks + label schema, call converter, same viewer gate); verify API tests PASS with `cd server/api && pytest`

## 3. Web COCO download

- [x] 3.1 Extend `web/src/api/export.ts` + `export.test.ts` (`fetchCocoExport`, `cocoFilename`); verify `npm test` covers filename/path
- [x] 3.2 Add Download COCO JSON control on Settings Export tab in `web/src/pages/ProjectSettingsPage.tsx`; verify `cd web && npm test && npm run build`

## 4. Plan sync

- [x] 4.1 Ensure `.cursor/plan/annotation-export-coco.md` exists and matches these tasks; tick OpenSpec checkboxes when done

## Workflow follow-up

- Archive change and sync specs after implementation + verify
- Commit/push only when user asks
