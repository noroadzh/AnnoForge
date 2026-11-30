# scaffold-server-api Implementation Plan

> **OpenSpec change:** `openspec/changes/scaffold-server-api/`  
> **For agentic workers:** Use OpenSpec apply / subagent-driven-development. Checkboxes live in OpenSpec `tasks.md` (source of truth).

**Goal:** Add lifecycle `docs/` tree and a runnable FastAPI skeleton in `server/api` with `/health`.

**Architecture:** FastAPI app under `server/api/app/` with routes/core/services/repositories; health is liveness-only. Docs are checklist + folder READMEs.

**Tech Stack:** FastAPI, uvicorn, pydantic-settings, pytest, httpx

## Global Constraints

- Scope: `docs/`, `server/api/` only — no `web/`, no `server/ml/`, no Docker Compose, no real infra clients
- Settings may define Postgres/Redis/MinIO/Celery URLs as placeholders unused by `/health`

## Tasks (mirror OpenSpec)

See `openspec/changes/scaffold-server-api/tasks.md`.
