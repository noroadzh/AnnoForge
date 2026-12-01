# Design

## Context

See proposal. `server/api` has auth/project/task/annotation. `server/ml` is empty.

## Goals / Non-Goals

**Goals:** ml mock service; PreLabelJob API; Celery task calling ml and writing candidates; eager tests.

**Non-Goals:** real models, Redis-required CI, WebSocket events, MinIO fetch of media (pass media_key as uri string).

## Decisions

1. **Celery + redis URL in settings; `task_always_eager` when `ANNOFORGE_CELERY_EAGER=true`** (default true in tests).
2. **httpx sync client inside Celery task** calling `ML_BASE_URL`.
3. **Mock adapter** returns a center-ish bbox `{x:10,y:10,w:100,h:80}` labeled `mock`.
4. **Job model** stores task_ids as JSON list for SQLite simplicity.
5. **ml package** separate `pyproject.toml` under `server/ml`.

## Risks

- [No Redis in CI] → eager mode  
- [Async SQLAlchemy in Celery] → open new async engine / asyncio.run in task
