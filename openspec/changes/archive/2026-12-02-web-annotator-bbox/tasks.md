# Tasks

## 1. Dependencies and types

- [x] 1.1 Add `fabric` dependency under `web/` and verify `npm install` succeeds
- [x] 1.2 Add annotation TS types + API `getAnnotations` / `putAnnotations` in `web/src/api/`; verify unit or typecheck via `npm run build` path later

## 2. Serializer and store (TDD)

- [x] 2.1 Implement `ShapeSerializer` (bbox ↔ DTO) with Vitest; verify tests pass
- [x] 2.2 Implement `annotationStore` (load/save/version/conflict/dirty) with Vitest mocks; verify tests pass

## 3. Canvas and page

- [x] 3.1 Implement `CanvasController` (init, draw bbox, select, delete, sync from DTOs)
- [x] 3.2 Build AnnotatorPage + side panel (label, image URL, Save/Reload); wire route and task table link; verify `npm test` + `npm run build`
- [x] 3.3 Manual/smoke: load empty → draw → save → reload persists; force 409 path shows conflict (document if hard to automate)

## 4. Docs

- [x] 4.1 Update `web/README.md` (+ root note if needed) for annotator route and image URL behavior; write/update `.cursor/plan/web-annotator-bbox.md`

## Workflow follow-up

- Archive `web-annotator-bbox` after implementation
- Sync `web-annotator-bbox` into `openspec/specs/`
