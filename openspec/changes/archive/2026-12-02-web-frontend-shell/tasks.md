# Tasks

## 1. Scaffold

- [x] 1.1 Scaffold Vite React-TS app under `web/` (keep repo `web/.gitkeep` replaced by package) and verify `npm install` + `npm run build` succeed
- [x] 1.2 Add Ant Design, React Router, Zustand, Vitest (+ Testing Library as needed); configure Vite proxy `/api` → `http://127.0.0.1:8000`; verify `npm test` runs empty/pass suite
- [x] 1.3 Write `.cursor/plan/web-frontend-shell.md` (writing-plans grade, link OpenSpec change) and verify file exists with Task steps mirroring this list

## 2. Auth UI

- [x] 2.1 Implement `web/src/api/http.ts` + auth API helpers + Vitest for 401/token header behavior; verify unit tests pass
- [x] 2.2 Implement `web/src/stores/authStore.ts` (login/register/logout/restore via `/auth/me`) with unit tests; verify tests pass
- [x] 2.3 Build Login/Register pages + ProtectedRoute + AppLayout logout; verify manual: register → login → refresh stays in → logout blocks `/projects`

## 3. Project / task navigation

- [x] 3.1 Implement projects/tasks API modules + `projectStore` / `taskStore` with unit tests for create/list state; verify tests pass
- [x] 3.2 Build ProjectList + create modal/form; verify against running API: create project appears in list
- [x] 3.3 Build ProjectDetail with task table + create task (modality, media_key); verify task appears; forbidden project shows error

## 4. Docs and integration check

- [x] 4.1 Update root `README.md` and `web/README.md` with start/proxy notes; verify documented commands are accurate
- [x] 4.2 Run `npm test` + `npm run build` in `web/`; smoke auth→project→task against local API; verify acceptance criteria in design §3

## Workflow follow-up

- Archive OpenSpec change `web-frontend-shell` after implementation review
- Sync delta specs `web-auth-ui` and `web-project-nav` into `openspec/specs/`
