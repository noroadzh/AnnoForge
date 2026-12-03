# Tasks: m4-openapi-ops-alerts

## 1. OpenAPI export

- [x] 1.1 Add `server/api/scripts/export_openapi.py` (and ML counterpart or dual-target) writing `docs/02-需求与设计/openapi/*.json`
- [x] 1.2 Run export once; commit snapshots
- [x] 1.3 Unit test: snapshots exist + required paths; export helper smoke
- [x] 1.4 Document regenerate command in API 设计概述 / server READMEs

## 2. Prometheus alerts

- [x] 2.1 Add `deploy/observability/alerts.yml` with `AnnoForgeApiDown` and `AnnoForgePrelabelFailed`
- [x] 2.2 Wire `rule_files` in `prometheus.yml`; mount alerts in `docker-compose.obs.yml`
- [x] 2.3 Extend `test_obs_prometheus_config` (and alerts content asserts)

## 3. Ops docs + backlog

- [x] 3.1 Add `docs/04-运维与运营/运维手册.md`
- [x] 3.2 Update `docs/00-文档清单.md`、`docs/04-运维与运营/README.md`、`.cursor/plan/srs-gap-priority-backlog.md`
- [x] 3.3 Write `.cursor/plan/m4-openapi-ops-alerts.md`（文首链本 OpenSpec）并按勾选实现

## 4. Verify

- [x] 4.1 Run relevant pytest; `openspec validate m4-openapi-ops-alerts` if available
- [x] 4.2 Archive change after green
