# web-frontend-shell 实现计划

> **OpenSpec 变更：** `openspec/changes/web-frontend-shell/`  
> **面向代理工作者：** 必选子技能：使用 superpowers:subagent-driven-development（推荐）或 superpowers:executing-plans，按任务逐步实现本计划。

**目标：** 脚手架 `web/`，对接在线主 API 交付认证 + 项目/任务导航（切片 A；无画布）。

**架构：** Vite SPA + React Router；Zustand store 管 auth/projects/tasks；精简 `api/http` 客户端（Bearer + 401 → 登录）；Ant Design 页面；Vite 代理 `/api` → `:8000`。

**技术栈：** React 19、TypeScript、Vite、Ant Design、Zustand、React Router、Vitest、npm。

## 全局约束

- 仅改 `web/` 及根/`web` README 说明；**不**改 `server/` API
- 消费既有端点：`/api/v1/auth/*`、`/api/v1/projects`、`/api/v1/projects/{id}/tasks`
- 范围外：Fabric、上传 UI、成员、导出、预标注、WebSocket
- `api/http` 与 store 走 TDD；页面以冒烟 + build 验证
- 界面文案中英文均可；除非 README 另有说明，标签宜与 API 字段一致的简短英文 —— 为与代码标识一致使用英文 UI 字符串

## 文件映射

| 路径 | 职责 |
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

### 任务 1：Vite 脚手架 + 依赖 + 代理

**文件：**
- 创建：`web/` Vite React-TS 目录树（替换 `.gitkeep`）
- 创建/修改：`web/vite.config.ts`、`web/package.json`
- 测试：`npm run build`、`npm test`

- [x] **步骤 1：脚手架**

```bash
cd /home/noroadzh/code/python/AnnoForge
# Prefer creating in place; if using npm create, generate into web/
npm create vite@latest web -- --template react-ts
cd web && npm install
```

- [x] **步骤 2：添加运行时/开发依赖**

```bash
npm install antd react-router-dom zustand
npm install -D vitest jsdom @testing-library/react @testing-library/jest-dom
```

- [x] **步骤 3：在 `vite.config.ts` 中配置代理 + vitest**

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

在 `package.json` scripts 中加入 `"test": "vitest run"`。

- [x] **步骤 4：验证**

```bash
cd web && npm test && npm run build
```

预期：测试通过（空或占位）；构建成功。

- [x] **步骤 5：提交**

```bash
git add web
git commit -m "chore(web): scaffold Vite React TS app with proxy"
```

---

### 任务 2：HTTP 客户端 + auth API（TDD）

**文件：**
- 创建：`web/src/api/http.ts`、`web/src/api/auth.ts`、`web/src/types/auth.ts`
- 测试：`web/src/api/http.test.ts`

**接口：**
- `getToken(): string | null` / `setToken(token: string | null): void` (localStorage key `annoforge_token`)
- `apiFetch<T>(path, init?): Promise<T>` — 前缀 `/api/v1`，附加 Bearer，401 时清除 token 并抛出
- Auth: `register`, `login` → `{ access_token }`; `me` → `User`

- [x] **步骤 1：Authorization 头的失败测试**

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

- [x] **步骤 2：运行 — 预期 FAIL**

```bash
cd web && npm test -- src/api/http.test.ts
```

- [x] **步骤 3：最小实现 `http.ts` + `auth.ts`**
- [x] **步骤 4：测试 PASS**
- [x] **步骤 5：提交** `feat(web): add apiFetch and auth client`

---

### 任务 3：authStore + Login/Register + 守卫

**文件：**
- 创建：`web/src/stores/authStore.ts`、pages、`ProtectedRoute`、`AppLayout`，接入 `App.tsx`
- 测试：`web/src/stores/authStore.test.ts`

**接口：**
- `useAuthStore`: `{ user, token, login, register, logout, restore }`
- 路由见 design §1

- [x] **步骤 1：Store 单测 — logout 清除 token**
- [x] **步骤 2：FAIL → 实现 store → PASS**
- [x] **步骤 3：页面 + 布局 + 路由**
- [x] **步骤 4：API 启动后手动冒烟**

```bash
# terminal A
cd server/api && source .venv/bin/activate && uvicorn app.main:app --port 8000
# terminal B
cd web && npm run dev
```

注册 → 项目 → 刷新 → 登出。

- [x] **步骤 5：提交** `feat(web): auth session UI and protected routes`

---

### 任务 4：项目 + 任务导航

**文件：**
- 创建：`web/src/api/projects.ts`、`tasks.ts`、stores、`ProjectListPage`、`ProjectDetailPage`
- 测试：create/list append 的 store 单测

**API 形态：**
- `POST /projects` body `{ name, description }`
- `POST /projects/{id}/tasks` body `{ modality, media_key }`

- [x] **步骤 1：createProject / createTask append 的 store 测试**
- [x] **步骤 2：实现 API + stores → PASS**
- [x] **步骤 3：UI 列表/详情/创建表单**
- [x] **步骤 4：冒烟创建项目 + 任务；错误 id → 报错**
- [x] **步骤 5：提交** `feat(web): project and task navigation`

---

### 任务 5：文档 + 验证

**文件：**
- 修改：`README.md`，创建 `web/README.md`
- OpenSpec：勾选 `openspec/changes/web-frontend-shell/tasks.md`

- [x] **步骤 1：记录 `npm run dev` + API 前置条件 + 代理**
- [x] **步骤 2：`cd web && npm test && npm run build`**
- [x] **步骤 3：勾选 OpenSpec 任务复选框**
- [x] **步骤 4：提交** `docs(web): document frontend shell start`

---

## 规格覆盖

| 能力 | 任务 |
|------------|-------|
| `web-auth-ui` | 2–3, 5 |
| `web-project-nav` | 4–5 |

## 自检

- 无 TBD 占位
- 无 server 变更
- 代理 + token 决策与 OpenSpec design.md 一致