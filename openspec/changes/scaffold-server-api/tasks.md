# Tasks

## 1. Project docs tree

- [x] 1.1 Create `docs/` folders (`01-售前与商务` … `05-测试`, `adr`) with per-folder README placeholders and verify paths exist
- [x] 1.2 Write `docs/00-文档清单.md` indexing each folder’s purpose and suggested docs; verify checklist references all six areas
- [x] 1.3 Write `docs/adr/README.md` naming convention; verify a reader can follow how to add an ADR

## 2. server/api package skeleton

- [x] 2.1 Add `server/api/pyproject.toml` (FastAPI, uvicorn, pydantic-settings, pytest, httpx) and verify `pip install -e ".[dev]"` (or equivalent) succeeds
- [x] 2.2 Create `server/api/app/` package: `main.py`, `core/settings.py`, `api/routes/health.py`, empty `services/` & `repositories/`; verify import `app.main:app` works
- [x] 2.3 Implement `GET /health` returning 200 and `{"status":"ok"}`; verify with pytest using TestClient
- [x] 2.4 Write `server/api/README.md` with start command; verify documented `uvicorn` command serves `/health`

## 3. Plan sync

- [x] 3.1 Write/update `.cursor/plan/scaffold-server-api.md` linking this OpenSpec change; verify plan tasks mirror `tasks.md`

## Workflow follow-up

- Archive the change after review (`openspec archive`)
- Optionally mention `docs/` in root `README.md` if not already covered
