# Tasks

## 1. Dependencies and settings

- [x] 1.1 Add sqlalchemy, alembic, aiosqlite, asyncpg, python-jose, passlib[bcrypt], email-validator to `server/api/pyproject.toml` and verify install succeeds
- [x] 1.2 Extend settings with `jwt_secret`, `jwt_expire_minutes`, `database_url` docs; verify settings load

## 2. Database layer

- [x] 2.1 Add SQLAlchemy Base, async engine/session, models (User, Membership, Project, Task, Annotation) and verify metadata creates on SQLite
- [x] 2.2 Add Alembic initial migration (or scripted revision) and verify upgrade path documented in README

## 3. Auth

- [x] 3.1 Implement security helpers + auth service/routes (register, login, me) and verify pytest covers success and duplicate/invalid cases
- [x] 3.2 Wire `get_current_user` dependency and verify protected routes return 401 without token

## 4. Project / Task / Annotation

- [x] 4.1 Implement project create/list/get with ownership membership and verify pytest
- [x] 4.2 Implement task create/list/get under project and verify pytest
- [x] 4.3 Implement annotation GET + PUT with version conflict (409) and verify pytest

## 5. App wiring and docs

- [x] 5.1 Mount `/api/v1` routers in `main.py`; lifespan creates tables for dev if configured; verify `/health` still 200
- [x] 5.2 Update `server/api/README.md` with auth/domain endpoints and test command; write `.cursor/plan/api-core-domain.md`

## Workflow follow-up

- Archive after review; consider archiving completed `scaffold-server-api`
