# web-annotator-bbox Implementation Plan

> **OpenSpec change:** `openspec/changes/web-annotator-bbox/`  
> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans.

**Goal:** Image bbox annotator on Fabric.js with load/save against task annotation API and version conflict handling.

**Architecture:** Annotator page hosts `CanvasController`; `ShapeSerializer` maps Fabric rects ↔ `{ann_type,label_id,payload}`; `annotationStore` owns version/items/dirty/error; explicit Save PUT; 409 → reload UX. Image from URL (media_key if http(s), else override/placeholder).

**Tech Stack:** Existing web stack + `fabric`; Vitest.

## Global Constraints

- Only `web/` (+ docs/plan/openspec); no `server/` changes
- Tools: bbox only; label free-text; no pan/zoom/polygon/upload/WS/prelabel
- Payload: `{ x, y, w, h }` image coordinates
- Verify: `cd web && npm test && npm run build`

## File map

| Path | Role |
|------|------|
| `web/src/features/annotation/ShapeSerializer.ts` | DTO ↔ Fabric |
| `web/src/features/annotation/CanvasController.ts` | Fabric lifecycle/tools |
| `web/src/stores/annotationStore.ts` | version, load, save |
| `web/src/api/annotations.ts` | GET/PUT helpers |
| `web/src/pages/AnnotatorPage.tsx` | UI shell |
| `web/src/App.tsx` | route |
| `web/src/pages/ProjectDetailPage.tsx` | link to annotator |

---

### Task 1: Dependency + API

- [x] Install `fabric`; add `web/src/api/annotations.ts` + types
- [x] `npm install` OK

### Task 2: Serializer + store (TDD)

- [x] Failing tests → `ShapeSerializer` round-trip bbox
- [x] Failing tests → `annotationStore` save success / 409 sets conflict
- [x] `npm test` pass

### Task 3: Canvas + page

- [x] `CanvasController`: background image, rect draw mode, selection, delete key/button, `loadFromItems` / `exportItems`
- [x] `AnnotatorPage`: current label, image URL field, Save, Reload on conflict
- [x] Route `/projects/:projectId/tasks/:taskId`; task table Name/ID → Link
- [x] `npm test && npm run build`

### Task 4: Docs + OpenSpec checkboxes

- [x] README notes; tick `openspec/changes/web-annotator-bbox/tasks.md`

## Spec coverage

| Requirement | Task |
|-------------|------|
| Open annotator + image | 3 |
| Draw/select/delete labeled bbox | 2–3 |
| Load/save + version conflict | 2–3 |

## Self-review

- No server media API in scope
- 409 path explicit
- Matches design decisions 1–6
