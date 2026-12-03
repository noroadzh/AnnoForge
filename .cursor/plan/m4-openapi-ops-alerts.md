# M4 OpenAPI + ops alerts Implementation Plan

> **OpenSpec:** [`openspec/changes/m4-openapi-ops-alerts/`](../../openspec/changes/m4-openapi-ops-alerts/)  
> **Design:** [`docs/superpowers/specs/2026-12-03-m4-openapi-ops-alerts-design.md`](../../docs/superpowers/specs/2026-12-03-m4-openapi-ops-alerts-design.md)  
> **For agentic workers:** TDD; checkbox progress; no Alertmanager / no web/ changes.

**Goal:** Archive regenerable OpenAPI snapshots; add Prometheus starter alerts; ship a short ops runbook.

**Architecture:** Scripts call `create_app().openapi()` and write JSON under `docs/02-需求与设计/openapi/`. Obs stack loads `alerts.yml` via `rule_files` + compose volume. Docs index links the runbook.

**Tech Stack:** FastAPI OpenAPI, Prometheus rules, Compose obs profile, pytest.

## Global Constraints

- Do not change metric names or business API behavior
- No Alertmanager
- Plans live in `.cursor/plan/`; code under `server/` + `deploy/` + `docs/`

---

## Task 1: Failing tests for OpenAPI archive + alerts config

- [x] 1.1 Add `server/api/tests/unit/test_openapi_archive.py` asserting snapshot paths exist with `/health` and `/api/v1/` (expect fail)
- [x] 1.2 Extend `test_obs_prometheus_config.py` for `rule_files` + alert names (expect fail)
- [x] 1.3 Run pytest; confirm failures

## Task 2: Export scripts + snapshots

- [x] 2.1 Create `server/api/scripts/export_openapi.py` writing api + ml JSON
- [x] 2.2 Run export; place files under `docs/02-需求与设计/openapi/`
- [x] 2.3 Re-run unit tests; green for archive asserts

## Task 3: Alerts + compose

- [x] 3.1 Add `deploy/observability/alerts.yml`
- [x] 3.2 Update `prometheus.yml` + `docker-compose.obs.yml` mount
- [x] 3.3 Green obs config tests

## Task 4: Docs + backlog

- [x] 4.1 Write `docs/04-运维与运营/运维手册.md`
- [x] 4.2 Update 文档清单、API 设计概述、ops README、srs-gap backlog
- [x] 4.3 Mark OpenSpec tasks complete; archive after verify

## Verify

```bash
cd server/api && .venv/bin/pytest tests/unit/test_openapi_archive.py tests/unit/test_obs_prometheus_config.py -q
```
