# 设计：M4 — OpenAPI 归档 + 运维告警起步

- 日期：2026-12-03
- 状态：按用户「继续 / 一律推荐、勿再选择」自动确认
- 前置：SRS §4 功能需求已收口；Compose/K8s/metrics/obs profile 已起步

## 目标

1. **字段级 OpenAPI 归档**：从运行中的 FastAPI app 导出主 API（及 ML）OpenAPI JSON，落盘到 `docs/`，可重复生成。
2. **Prometheus 告警规则起步**：在现有 obs profile 上增加 `rule_files`（实例 down、预标 failed 堆积），不引入 Alertmanager。
3. **短运维手册**：健康/就绪/指标/告警/密钥与备份指针，勾掉文档清单中 M4「按需」的手册与告警项。

## 非目标

- Alertmanager / 多服务 SLO / 生产 HA
- 邮件通知、全局管理后台、SSO、OT、真 LLM、像素掩膜
- 全页 Playwright E2E
- 改业务 API 行为或 metrics 语义（仅消费现有 `annoforge_up` / `annoforge_prelabel_jobs`）

## 方案

### A. OpenAPI 导出

1. 脚本：`server/api/scripts/export_openapi.py`（及 `server/ml/scripts/export_openapi.py` 或单脚本双入口）调用 `create_app().openapi()`，写入：
   - `docs/02-需求与设计/openapi/annoforge-api.v1.json`
   - `docs/02-需求与设计/openapi/annoforge-ml.v1.json`
2. README / API 设计概述增加「如何重新导出」一行命令。
3. 单元测：脚本可跑通；导出文件含关键 path（如 `/health`、`/api/v1/projects`）。

### B. 告警规则

1. `deploy/observability/alerts.yml`：Prometheus recording/alerting rules：
   - `AnnoForgeApiDown`：`annoforge_up == 0`（for 1m）
   - `AnnoForgePrelabelFailed`：`annoforge_prelabel_jobs{status="failed"} > 0`（for 5m，demo 阈值）
2. `prometheus.yml`：`rule_files: [alerts.yml]`（路径相对 compose 挂载）。
3. 单测：配置含 `rule_files`；alerts 文件含上述 alert 名。

### C. 运维手册

1. 新增 `docs/04-运维与运营/运维手册.md`：Compose/obs 入口、探针、示例告警含义、密钥轮换指针、备份「MinIO + Postgres 卷」原则（不做自动化备份脚本）。
2. 更新 `docs/00-文档清单.md`、`.cursor/plan/srs-gap-priority-backlog.md`。

## 验收

- 导出 JSON 存在且可再生；docs 清单 OpenAPI 项勾选
- `docker compose … --profile obs` 的 Prometheus 加载规则文件（配置级验证即可）
- 运维手册可独立阅读完成日常联调排查

## 推荐序（本变更之后仍可选）

1. 全页 E2E smoke  
2. 邮件通知 / 管理后台（产品增强）  
3. ADR 延后项（SSO / OT / 掩膜 / 真 LLM）  
