# Tasks

## 1. ML service

- [x] 1.1 Scaffold `server/ml` FastAPI with health, models, infer + mock adapter; verify pytest
- [x] 1.2 Document start command in `server/ml/README.md`

## 2. API prelabel + Celery

- [x] 2.1 Add PreLabelJob model + Alembic revision; wire repository/service
- [x] 2.2 Add Celery app + prelabel task (httpx → ml, write candidates); support eager mode
- [x] 2.3 Add routes create/get/retry under `/api/v1`; verify pytest with eager + httpx mock or live ASGI

## 3. Docs / plan

- [x] 3.1 Update READMEs and `.cursor/plan/prelabel-celery-ml-mock.md`; mark tasks done
