# Proposal: m4-openapi-ops-alerts

## Why

SRS §4 功能已收口；文档清单仍缺字段级 OpenAPI 归档，M4「运维手册/告警」仍为按需未交付。需要以最小增量补齐可复现的契约快照与可观测告警起步。

## What Changes

- 从 FastAPI app 导出主 API 与 ML 的 OpenAPI JSON，归档到 `docs/02-需求与设计/openapi/`
- 提供可重复执行的导出脚本与文档说明
- Prometheus 增加 `rule_files` 告警规则（API down、预标 failed）
- obs Compose 挂载告警规则文件
- 新增短运维手册；更新文档清单与 backlog

## Capabilities

### New Capabilities

- `api-openapi-archive`：主 API / ML OpenAPI 字段级归档与可再生导出

### Modified Capabilities

- `api-metrics`：在现有 scrape 配置上增加 Prometheus 告警规则起步
- `project-docs`：运维手册与文档清单勾选 OpenAPI/告警/手册项

## Impact

- **In scope:** `server/api`（导出脚本 + 测试）、`server/ml`（导出脚本）、`deploy/observability/`、`docker-compose.obs.yml`、`docs/`、`.cursor/plan/`
- **Out of scope:** Alertmanager、邮件、SSO、OT、真 LLM、像素掩膜、全页 E2E、改业务 API/metrics 语义
- **web/:** 不改
