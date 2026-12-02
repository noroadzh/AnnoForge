# Tasks

## 1. API and store

- [x] 1.1 Add `web/src/api/prelabel.ts` + types; Vitest for request payload shape helpers if any
- [x] 1.2 Add `prelabelStore` (create/poll/status) with mocked API tests; verify pass

## 2. Realtime

- [x] 2.1 Add WS client helper + `useProjectSocket`; unit-test event dispatch parsing; configure Vite `/api` `ws: true`
- [x] 2.2 Wire notifications + reload callbacks on AnnotatorPage

## 3. Annotator UX

- [x] 3.1 Extend serializer/controller for candidate styling; Run prelabel + Accept buttons; verify `npm test` + `npm run build`
- [x] 3.2 Update `web/README.md`; write `.cursor/plan/web-prelabel-ws.md`; tick OpenSpec tasks

## Workflow follow-up

- Archive `web-prelabel-ws` after implementation
- Sync `web-prelabel-ui` and `web-realtime-ui` into `openspec/specs/`
