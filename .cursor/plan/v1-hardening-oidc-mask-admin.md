# V1 Hardening (OIDC / Mask / Admin) Implementation Plan

> **OpenSpec:** `openspec/changes/v1-hardening-oidc-mask-admin/`  
> **Design:** `docs/superpowers/specs/2026-12-03-v1-hardening-oidc-mask-admin-design.md`  
> **For agentic workers:** Use TDD; checkboxes below.

**Goal:** Ship AnnoForge 1.0-quality OIDC (PKCE), canvas mask brush, platform-admin gating, and doc tone.

**Architecture:** API owns OIDC token exchange + admin me; web consumes `/admin/me` and draws mask overlay client-side into existing `ann_type: mask` payload.

**Tech Stack:** FastAPI, httpx, Redis/cookie state, React+Fabric helpers, Vitest/pytest

## Global Constraints

- No OT; no multi-IdP federation; stub LLM default unchanged when `LLM_*` unset
- Plans live in `.cursor/plan/`; code only in `web/` + `server/`

---

### Task 1: OIDC PKCE + tests

**Files:** `server/api/app/services/oidc_service.py` (new), `server/api/app/api/routes/oidc.py`, `server/api/tests/unit/test_oidc_service.py` (new), settings if needed

- [x] Write failing tests for 501, email JIT via mocked token exchange, missing email 422
- [x] Implement discovery, PKCE state store, callback exchange, JWT redirect
- [x] Pass tests

### Task 2: Inactive login

**Files:** `auth_service.py`, unit/auth tests

- [x] Fail login when `is_active` is false; add test

### Task 3: Admin me + API tests

**Files:** `admin.py`, `schemas/admin.py`, `tests/test_admin_api.py`

- [x] `GET /admin/me`; tests for me/list/patch/self-disable

### Task 4: Web admin gate

**Files:** `web/src/api/admin.ts`, `AppLayout.tsx`, `AdminPage.tsx`

- [x] Call `/admin/me`; hide Admin nav; soft-block page

### Task 5: Mask brush

**Files:** `maskBrush.ts`, `maskBrush.test.ts`, `AnnotatorPage.tsx`, `CanvasController.ts`

- [x] Overlay draw/clear/export helpers + UI mode; keep upload

### Task 6: Docs/ADR

**Files:** ADR 0009/0011, README, `server/ml/README.md`, ops handbook, backlog, completion notes

- [x] 1.0 wording

### Task 7: Verify

- [x] API `124 passed`; web `105 passed`
