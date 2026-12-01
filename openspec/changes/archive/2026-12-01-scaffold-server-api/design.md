# Design

## Context

See `proposal.md` — Why. `server/api/` currently has only `.gitkeep`. Stack is locked to FastAPI + pydantic-settings; infra clients are deferred. Project docs currently live only in `README.md` / `AGENTS.md`.

## Goals / Non-Goals

**Goals:**
- Runnable FastAPI app with layered package layout and `/health`
- Settings placeholders for Postgres/Redis/MinIO/Celery (unused by health)
- `docs/` tree matching agreed lifecycle layout + checklist
- Pytest covering health behavior

**Non-Goals:**
- Real DB/Redis/MinIO/Celery wiring or Docker Compose
- Auth, projects/tasks domain APIs, `server/ml` or `web` work

## Decisions

1. **Package layout under `server/api/app/`** — `api/routes`, `core`, `services`, `repositories` mirrors AGENTS layering. Alternative: flat `main.py` only — rejected (harder to grow).
2. **`GET /health` returns JSON `{"status":"ok"}`** — simple liveness, no dependency probes. Alternative: deep health checking deps — rejected for option A scope.
3. **`pyproject.toml` + optional `requirements.txt` export** — modern Python packaging; keep README start via `uvicorn app.main:app`.
4. **Docs as checklist + per-folder README** — avoid inventing long empty specs; `02-需求与设计` links to `AGENTS.md` for stack truth.
5. **Executable plan also in `.cursor/plan/`** — per project workflow; OpenSpec tasks remain source for apply checkboxes.

## Risks / Trade-offs

- [Settings look “ready” but unused] → README states placeholders only; health must not import drivers.
- [Docs drift from AGENTS] → checklist points to AGENTS for stack; avoid duplicating stack tables in every folder.

## Migration Plan

Greenfield add only; no migration. Rollback = delete added files / revert change commit.
