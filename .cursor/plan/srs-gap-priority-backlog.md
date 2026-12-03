# SRS / 产品缺口 backlog

> 对照：`docs/02-需求与设计/需求规格说明.md`  
> 更新：2026-12-03（**1.0**；含 v1-hardening OIDC/掩膜画刷/管理台）

## 1.0 已交付

| 区块 | 状态 |
|------|------|
| F-AUTH / F-PRJ / F-IMG / F-ML / F-COL-01 / F-UX | DONE |
| F-VID / F-TXT / F-AUD / F-LLM UI | DONE（含工作室加深） |
| F-COL-02 | soft lock DONE；OT 否决 ADR 0012 |
| M0–M4 | DONE |
| O1–O8 可选增强 | DONE（已归档） |
| 1.0 硬化 | OpenSpec `v1-hardening-oidc-mask-admin`：完整 OIDC+PKCE、掩膜画刷、Admin 门禁、文档 1.0 口径 |
| 完整日志 | `archive/2026-12-03-full-logging`：`system_logs` + 审计加厚 + Admin 查询 |

设计：[`docs/superpowers/specs/2026-12-03-v1-hardening-oidc-mask-admin-design.md`](../../docs/superpowers/specs/2026-12-03-v1-hardening-oidc-mask-admin-design.md)、[`2026-12-03-full-logging-design.md`](../../docs/superpowers/specs/2026-12-03-full-logging-design.md)。

## 1.0 之后（非本变更）

- 掩膜导出格式矩阵（COCO RLE 等）
- 多 IdP 联邦 / SAML
- 生产 HA Alertmanager / 自动备份 Job
- ML 系统日志入库；Loki/ELK
