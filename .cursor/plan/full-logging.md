# Full logging Implementation Plan

> **OpenSpec:** `openspec/changes/full-logging/`  
> **Design:** `docs/superpowers/specs/2026-12-03-full-logging-design.md`

**Goal:** Queryable system logs (platform admin) + thicker security/ops audit.

**Architecture:** Postgres `system_logs` via logging Handler; extend `audit_events`; Admin UI tabs.

**Tech Stack:** FastAPI, SQLAlchemy, Alembic, React Ant Design, pytest/vitest

---

### Task 1–2: Model + handler
- [ ] Add `SystemLog` model, migration, settings
- [ ] `DbLogHandler` + lifespan install; retention delete

### Task 3: Admin system-logs API
- [ ] Route + schema + tests (403 / filter)

### Task 4: Audit widen
- [ ] Nullable `actor_id` if needed; login/disable/prelabel/oidc hooks; `GET /admin/audit-events`

### Task 5–6: Web + docs
- [ ] AdminPage System logs (+ security audit)
- [ ] Ops handbook / env / SRS

### Task 7: Verify
```bash
cd server/api && .venv/bin/pytest -q
cd web && npm test
```
