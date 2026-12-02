# Design

## Context

See `proposal.md` — Why. `web/` is empty (`.gitkeep` only). Backend auth/projects/tasks APIs already exist under `/api/v1`. Locked frontend stack: React + TypeScript + Zustand + Ant Design (+ Fabric later). Detailed design doc suggests `pages/` + `stores/` + `api/`; slice A omits Fabric/workers/collab.

## Goals / Non-Goals

**Goals:**
- Runnable Vite app with proxy to API
- Auth session UX + project/task navigation CRUD (create project/task)
- Thin domain stores ready for later annotator page

**Non-Goals:**
- Canvas, upload, members, export, prelabel, WebSocket UI
- Changing server contracts
- Full E2E suite (Vitest unit for client helpers/stores only)

## Decisions

1. **Vite + React 19 + TS + React Router + Ant Design + Zustand**  
   Matches ADR/locked stack. Alternative (CRA) rejected as unmaintained; Next.js rejected (static SPA behind Nginx is enough).

2. **Thin `api/http` + domain modules**  
   Central fetch with Bearer + 401 handling. Alternatives: raw fetch in pages (harder to extend); TanStack Query deferred to later slice.

3. **Token in `localStorage`**  
   Simple for local/dev. Alternative: memory-only (loses refresh). HttpOnly cookie would need backend change — out of scope.

4. **Routes:** `/login`, `/register`, `/projects`, `/projects/:id`  
   Task list embedded in project detail (no separate `/tasks` route yet).

5. **Create task via form fields `modality` + `media_key`**  
   Uses existing POST tasks API; media upload UI deferred.

6. **Package manager: npm** (default Vite scaffold) unless repo later standardizes on pnpm — record in README.

## Risks / Trade-offs

- [API down during demo] → Clear Ant error; document `uvicorn` + proxy in README  
- [CORS] → Prefer same-origin `/api` proxy in dev; production Nginx later  
- [Token XSS] → Accept for M1 shell; harden later if needed  
- [Detailed design `features/` layout vs flat `pages/`] → Start flat for A; can move to `features/` when canvas lands without breaking API layer

## Migration Plan

- Greenfield `web/` package; no data migration  
- Rollback: remove/ignore `web/` build; API unchanged

## Open Questions

- None material for slice A (package manager fixed to npm above)
