# SRS 缺口优先级 backlog

> 对照：`docs/02-需求与设计/需求规格说明.md`  
> 更新：2026-12-03（M4：OpenAPI 归档 + 告警起步 + 运维手册）

## 跳过 / 延后（ADR，非本基线必做）

| ID | 说明 | ADR |
|----|------|-----|
| F-COL-02 OT | soft lock only | [0007](../../docs/adr/0007-task-soft-lock.md) |
| F-IMG-02 像素掩膜 | 多边形近似 | [0005](../../docs/adr/0005-segmentation-polygon-approx.md) |
| F-ML-04 真 LLM | stub | [0008](../../docs/adr/0008-llm-preference-stub-export.md) |
| SSO | 本地 JWT | [0006](../../docs/adr/0006-jwt-local-auth.md) |

## SRS §4 功能需求状态

| 区块 | 状态 |
|------|------|
| F-AUTH / F-PRJ / F-IMG / F-ML / F-COL-01 / F-UX | **基线 DONE** |
| F-VID / F-TXT / F-AUD / F-LLM UI | **MVP DONE** |
| F-COL-02 | soft lock DONE；OT 延后 |

## M4 / 文档观测

| 项 | 状态 |
|----|------|
| Compose / K8s / metrics / obs | DONE |
| OpenAPI 字段级归档 | DONE（`docs/02-需求与设计/openapi/`） |
| Prometheus 起步告警 | DONE（`deploy/observability/alerts.yml`） |
| 运维手册起步 | DONE（`docs/04-运维与运营/运维手册.md`） |

## 工作室加深（2026-12-03）

| 切片 | 状态 |
|------|------|
| 1 文本划词 | DONE |
| 2 音频波形拖选 | DONE |
| 3 视频时间轴 | DONE |
| 4 列表锁 + admin 强解 | DONE（本变更） |

## 仍可选（非硬缺口）

邮件通知、全局管理后台、真 LLM、SSO、OT、像素掩膜、Alertmanager、全页 E2E。

