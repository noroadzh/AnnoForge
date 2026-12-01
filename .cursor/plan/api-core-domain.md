# api-core-domain Implementation Plan

> **OpenSpec:** `openspec/changes/api-core-domain/`  
> Checkbox source of truth: OpenSpec `tasks.md`

**Goal:** JWT auth + Project/Task/Annotation CRUD on `server/api` with SQLAlchemy.

**Tech:** FastAPI, SQLAlchemy 2 async, Alembic, aiosqlite (tests), JWT, passlib

## Global Constraints

- Scope: `server/api/` only
- No Celery/ml/MinIO I/O/WebSocket
- Annotation PUT uses optimistic `version`

## Tasks

See `openspec/changes/api-core-domain/tasks.md`.
