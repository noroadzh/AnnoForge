# annotation-export-coco Implementation Plan

> **OpenSpec change:** `openspec/changes/annotation-export-coco/`  
> **For agentic workers:** REQUIRED SUB-SKILL: subagent-driven-development or executing-plans. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add server-side COCO JSON export and a Settings download button alongside the existing annotations JSON export.

**Architecture:** New `GET …/export/coco` loads image tasks + annotations + label schema, converts via pure `coco_export` helpers, returns COCO document. Web calls that endpoint and downloads via existing blob helper.

**Tech Stack:** FastAPI (`server/api`), React/Ant (`web/`), Vitest + pytest.

## Global Constraints

- Touch `server/api/` and `web/` only; no `server/ml/`
- Do not change `/export/annotations` contract
- Skip VOC/YOLO txt, image zip, RLE, width/height probing
- Verify: `cd server/api && pytest`；`cd web && npm test && npm run build`

## File map

| Path | Role |
|------|------|
| `server/api/app/services/coco_export.py` | Pure COCO builder |
| `server/api/app/api/routes/export.py` | New coco route |
| `server/api/tests/unit/test_coco_export.py` | Unit mapping tests |
| `server/api/tests/test_export_coco.py` | API tests |
| `web/src/api/export.ts` | `fetchCocoExport`, `cocoFilename` |
| `web/src/api/export.test.ts` | Filename / path tests |
| `web/src/pages/ProjectSettingsPage.tsx` | COCO download button |

---

### Task 1: COCO converter (TDD)

- [x] Unit tests + `coco_export.py`
- [x] `pytest tests/unit/test_coco_export.py` PASS

### Task 2: Export route (TDD)

- [x] API tests + `GET …/export/coco`
- [x] `cd server/api && pytest` — 35 passed

### Task 3: Web download

- [x] `fetchCocoExport` / `cocoFilename` + Settings button
- [x] `cd web && npm test && npm run build` PASS

### Task 4: Checkboxes

- [x] OpenSpec tasks + this plan ticked

## Spec coverage

| Capability | Tasks |
|------------|-------|
| `annotation-export` | 1–2 |
| `web-export-ui` | 3 |
