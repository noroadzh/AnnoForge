# discard-prelabel-candidates Implementation Plan

> **OpenSpec change:** `openspec/changes/discard-prelabel-candidates/`

**Goal:** Explicit discard of prelabel candidates (F-ML-03).

**Architecture:** Mirror accept-prelabel; hard-delete candidates; Annotator Discard button.

**Tech Stack:** FastAPI + React existing stacks.

## Global Constraints

- Dual-side `server/api` + `web`; no ml changes
- Verify: api pytest; web npm test + build

## File map

| Path | Role |
|------|------|
| `server/api/app/services/task_service.py` | `discard_prelabel` |
| `server/api/app/api/routes/tasks.py` | route |
| `server/api/app/api/schemas/task.py` | request schema reuse/add |
| `server/api/tests/test_discard_prelabel.py` | API tests |
| `web/src/api/prelabel.ts` | client |
| `web/src/pages/AnnotatorPage.tsx` | button |

---

- [ ] Task 1 API
- [ ] Task 2 Web
- [ ] Task 3 checkboxes
