# web-batch-media-upload Implementation Plan

> **OpenSpec change:** `openspec/changes/web-batch-media-upload/`  
> **For agentic workers:** REQUIRED SUB-SKILL: subagent-driven-development or executing-plans.

**Goal:** Multi-select image upload on project page via sequential existing upload API.

**Architecture:** `uploadProjectMediaBatch` helper; ProjectDetailPage `multiple` Upload; toast + reload.

**Tech Stack:** Existing React/Ant upload + media API.

## Global Constraints

- `web/` only; no new backend
- Sequential uploads; partial failure continues
- Verify: `cd web && npm test && npm run build`

## File map

| Path | Role |
|------|------|
| `web/src/api/media.ts` | batch helper |
| `web/src/api/media.test.ts` | Vitest |
| `web/src/pages/ProjectDetailPage.tsx` | multiple Upload |
| `web/README.md` | note batch upload |

---

### Task 1: Helper (TDD)

- [x] `uploadProjectMediaBatch` ok/fail summary tests

### Task 2: UI + verify

- [x] Multiple upload wiring
- [x] `npm test` + `npm run build`

### Task 3: Docs + checkboxes

- [x] README; tick tasks

## Spec coverage

| Capability | Tasks |
|------------|-------|
| `web-media-upload` | 1–2 |
