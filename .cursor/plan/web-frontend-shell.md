# web-frontend-shell Implementation Plan

> **OpenSpec change:** `openspec/changes/web-frontend-shell/`  
> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Scaffold `web/` and deliver auth + project/task navigation against the live main API (slice A; no canvas).

**Architecture:** Vite SPA with React Router; Zustand stores for auth/projects/tasks; thin `api/http` client with Bearer + 401 → login; Ant Design pages; Vite proxy `/api` → `:8000`.

**Tech Stack:** React 19, TypeScript, Vite, Ant Design, Zustand, React Router, Vitest, npm.

## Global Constraints

- Only modify `web/` plus root/`web` README notes; **no** `server/` API changes
- Consume existing endpoints: `/api/v1/auth/*`, `/api/v1/projects`, `/api/v1/projects/{id}/tasks`
- Out of scope: Fabric, upload UI, members, export, prelabel, WebSocket
- TDD for `api/http` and stores; pages verified by smoke + build
- Chinese or English UI copy OK; prefer concise English labels matching API fields unless README says otherwise — use English UI strings for consistency with code identifiers

## File map

| Path | Responsibility |
|------|----------------|
| `web/package.json` | deps, scripts |
| `web/vite.config.ts` | proxy + vitest |
| `web/src/api/http.ts` | fetch wrapper |
| `web/src/api/auth.ts` | register/login/me |
| `web/src/api/projects.ts` | list/create/get |
| `web/src/api/tasks.ts` | list/create |
| `web/src/stores/authStore.ts` | session |
| `web/src/stores/projectStore.ts` | project list/detail |
| `web/src/stores/taskStore.ts` | tasks for project |
| `web/src/pages/*` | Login, Register, ProjectList, ProjectDetail |
| `web/src/components/AppLayout.tsx` | shell |
| `web/src/components/ProtectedRoute.tsx` | gate |
| `web/src/types/*` | DTO types |
| `web/src/App.tsx` | routes |
| `web/README.md` | start instructions |

---

### Task 1: Vite scaffold + deps + proxy

**Files:**
- Create: `web/` Vite React-TS tree (replace `.gitkeep`)
- Create/Modify: `web/vite.config.ts`, `web/package.json`
- Test: `npm run build`, `npm test`

- [x] **Step 1: Scaffold**

```bash
cd /home/noroadzh/code/python/AnnoForge
# Prefer creating in place; if using npm create, generate into web/
npm create vite@latest web -- --template react-ts
cd web && npm install
```

- [x] **Step 2: Add runtime/dev deps**

```bash
npm install antd react-router-dom zustand
npm install -D vitest jsdom @testing-library/react @testing-library/jest-dom
```

- [x] **Step 3: Proxy + vitest in `vite.config.ts`**

```ts
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      "/api": { target: "http://127.0.0.1:8000", changeOrigin: true },
      "/health": { target: "http://127.0.0.1:8000", changeOrigin: true },
      "/ready": { target: "http://127.0.0.1:8000", changeOrigin: true },
    },
  },
  test: {
    environment: "jsdom",
    globals: true,
  },
});
```

Add `"test": "vitest run"` to `package.json` scripts.

- [x] **Step 4: Verify**

```bash
cd web && npm test && npm run build
```

Expected: tests pass (empty or placeholder); build succeeds.

- [x] **Step 5: Commit**

```bash
git add web
git commit -m "chore(web): scaffold Vite React TS app with proxy"
```

---

### Task 2: HTTP client + auth API (TDD)

**Files:**
- Create: `web/src/api/http.ts`, `web/src/api/auth.ts`, `web/src/types/auth.ts`
- Test: `web/src/api/http.test.ts`

**Interfaces:**
- `getToken(): string | null` / `setToken(token: string | null): void` (localStorage key `annoforge_token`)
- `apiFetch<T>(path, init?): Promise<T>` — prefixes `/api/v1`, attaches Bearer, on 401 clears token and throws
- Auth: `register`, `login` → `{ access_token }`; `me` → `User`

- [x] **Step 1: Failing test for Authorization header**

```ts
import { afterEach, describe, expect, it, vi } from "vitest";
import { apiFetch, setToken } from "./http";

describe("apiFetch", () => {
  afterEach(() => {
    setToken(null);
    vi.unstubAllGlobals();
  });

  it("sends Bearer token when present", async () => {
    setToken("abc");
    const fetchMock = vi.fn().mockResolvedValue(
      new Response(JSON.stringify({ ok: true }), { status: 200 }),
    );
    vi.stubGlobal("fetch", fetchMock);
    await apiFetch("/auth/me");
    expect(fetchMock.mock.calls[0][0]).toBe("/api/v1/auth/me");
    expect(fetchMock.mock.calls[0][1].headers.get("Authorization")).toBe(
      "Bearer abc",
    );
  });
});
```

- [x] **Step 2: Run — expect FAIL**

```bash
cd web && npm test -- src/api/http.test.ts
```

- [x] **Step 3: Implement `http.ts` + `auth.ts` minimally**
- [x] **Step 4: Tests PASS**
- [x] **Step 5: Commit** `feat(web): add apiFetch and auth client`

---

### Task 3: authStore + Login/Register + guards

**Files:**
- Create: `web/src/stores/authStore.ts`, pages, `ProtectedRoute`, `AppLayout`, wire `App.tsx`
- Test: `web/src/stores/authStore.test.ts`

**Interfaces:**
- `useAuthStore`: `{ user, token, login, register, logout, restore }`
- Routes as design §1

- [x] **Step 1: Store unit test — logout clears token**
- [x] **Step 2: FAIL → implement store → PASS**
- [x] **Step 3: Pages + layout + router**
- [x] **Step 4: Manual smoke with API up**

```bash
# terminal A
cd server/api && source .venv/bin/activate && uvicorn app.main:app --port 8000
# terminal B
cd web && npm run dev
```

Register → Projects → refresh → logout.

- [x] **Step 5: Commit** `feat(web): auth session UI and protected routes`

---

### Task 4: Projects + tasks navigation

**Files:**
- Create: `web/src/api/projects.ts`, `tasks.ts`, stores, `ProjectListPage`, `ProjectDetailPage`
- Test: store unit tests for create/list append

**API shapes:**
- `POST /projects` body `{ name, description }`
- `POST /projects/{id}/tasks` body `{ modality, media_key }`

- [x] **Step 1: Store tests for createProject / createTask append**
- [x] **Step 2: Implement API + stores → PASS**
- [x] **Step 3: UI list/detail/create forms**
- [x] **Step 4: Smoke create project + task; open bad id → error**
- [x] **Step 5: Commit** `feat(web): project and task navigation`

---

### Task 5: Docs + verify

**Files:**
- Modify: `README.md`, create `web/README.md`
- OpenSpec: check off `openspec/changes/web-frontend-shell/tasks.md`

- [x] **Step 1: Document `npm run dev` + API prerequisite + proxy**
- [x] **Step 2: `cd web && npm test && npm run build`**
- [x] **Step 3: Tick OpenSpec task checkboxes**
- [x] **Step 4: Commit** `docs(web): document frontend shell start`

---

## Spec coverage

| Capability | Tasks |
|------------|-------|
| `web-auth-ui` | 2–3, 5 |
| `web-project-nav` | 4–5 |

## Self-review

- No TBD placeholders
- No server mutations
- Proxy + token decisions match OpenSpec design.md
