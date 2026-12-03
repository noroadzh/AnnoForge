# Design: m4-openapi-ops-alerts

## Context

- `/metrics` 与 obs profile（Prometheus + Grafana）已存在；Alertmanager 明确延后。
- OpenAPI 由 FastAPI 运行时生成，仓库尚无版本化快照。
- 文档清单未勾选 OpenAPI；运维手册/告警条目仍空。

## Goals / Non-Goals

**Goals:** 可再生 OpenAPI 归档；Prometheus 规则文件可加载；短运维手册可独立使用。

**Non-Goals:** Alertmanager、改 metric 名、业务行为变更、自动化备份脚本。

## Decisions

1. **导出方式**：Python 脚本 import `create_app` → `app.openapi()` → 写 JSON（缩进 2）。不在 CI 强制 diff（本轮仅脚本 + 提交快照 + 单测校验关键 path）。
2. **落点**：`docs/02-需求与设计/openapi/annoforge-api.v1.json`、`annoforge-ml.v1.json`。
3. **告警**：仅两条 demo 级规则；阈值宽松，避免本地 compose 噪音。规则文件与 `prometheus.yml` 同目录；compose 额外挂载 `alerts.yml`。
4. **手册**：单文件 `docs/04-运维与运营/运维手册.md`，链回现有 README / `.env.example` / k8s README。

## Risks

- 导出依赖 app import（settings/env）：脚本应在无真实 DB 时仍能生成 schema（FastAPI openapi 不连库）。
- Compose 只挂了单文件 `prometheus.yml`：必须同步挂载 `alerts.yml`，否则 `rule_files` 启动失败。

## Migration

无数据迁移。首次落地提交生成的 JSON 快照；之后 API 变更时手工/脚本重导。
