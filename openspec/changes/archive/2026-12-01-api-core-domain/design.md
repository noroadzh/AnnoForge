# Design

## Context

See proposal. Existing `server/api` has FastAPI + `/health` + settings placeholders. Detailed design docs already outline tables and layers.

## Goals / Non-Goals

**Goals:**
- Async SQLAlchemy models + session; create_all or Alembic for schema
- JWT auth; project/task/annotation APIs under `/api/v1`
- SQLite for pytest; Postgres URL remains default setting
- Optimistic lock on `tasks.annotation_version`

**Non-Goals:**
- Real MinIO I/O, Celery, ml service, WebSocket, complex RBAC beyond owner

## Decisions

1. **Async SQLAlchemy 2 + aiosqlite in tests** — matches FastAPI async. Default settings keep Postgres URL; tests override `ANNOFORGE_DATABASE_URL=sqlite+aiosqlite:///:memory:` or file.
2. **JWT via python-jose + passlib bcrypt** — standard, simple.
3. **Memberships table** — creator gets `admin` row; access checks via membership.
4. **Annotations as rows** — replace-all on PUT for M1 simplicity (delete+insert in transaction).
5. **Alembic env** — initial migration generated; tests may use `Base.metadata.create_all` for speed.
6. **media_key optional string** — no upload binary in this change.

## Risks / Trade-offs

- [bcrypt/passlib on Python 3.14] → pin compatible versions or use pwdlib/bcrypt directly if needed
- [SQLite vs Postgres JSON] → use JSON type compatible with both
- [In-memory SQLite + async] → use StaticPool / check_same_thread for tests

## Migration Plan

Greenfield tables. Rollback = drop tables / revert commit.
