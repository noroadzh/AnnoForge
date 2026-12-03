# SRS 缺口优先级 backlog

> 对照：`docs/02-需求与设计/需求规格说明.md`  
> 更新：2026-12-03（SRS 同步；可选增强程序立项）

## 基线 / 工作室（已交付）

| 区块 | 状态 |
|------|------|
| F-AUTH / F-PRJ / F-IMG / F-ML / F-COL-01 / F-UX | 基线 DONE |
| F-VID / F-TXT / F-AUD / F-LLM UI | MVP + 工作室加深 DONE |
| F-COL-02 | soft lock + 列表徽标 + admin 强解 DONE；**OT 仍属可选程序** |
| M0–M4 | DONE（含 OpenAPI、起步告警、运维手册） |

## 可选增强程序（用户：都做）

按推荐序分独立 OpenSpec×plan；**涉及 ADR 的切片先 supersede ADR 再实现**。

| # | 切片 | 说明 | ADR |
|---|------|------|-----|
| O1 | Alertmanager | Prometheus 告警路由到本地 AM | **DONE**（`2026-12-03-obs-alertmanager`） |
| O2 | 全页 E2E smoke | Playwright：登录→项目→打开标注 | 下一刀 |
| O3 | 邮件通知 | 任务指派 / 质检结果（SMTP 可配置；dev 可控制台 sink） | — |
| O4 | 全局管理后台 | 用户/项目只读列表 + 禁用用户（admin） | — |
| O5 | 真 LLM | `llm-preference` real 路径（API key / 模型配置） | 修订 [0008](../../docs/adr/0008-llm-preference-stub-export.md) |
| O6 | 像素掩膜 | 画布 brush/mask 导出（或明确仍多边形） | 修订 [0005](../../docs/adr/0005-segmentation-polygon-approx.md) |
| O7 | SSO | OIDC 登录旁路（保留本地 JWT） | 修订 [0006](../../docs/adr/0006-jwt-local-auth.md) |
| O8 | OT/CRDT | 同任务共编（或再确认不做） | 修订 [0007](../../docs/adr/0007-task-soft-lock.md) |

设计总览：[`docs/superpowers/specs/2026-12-03-optional-enhancements-program-design.md`](../../docs/superpowers/specs/2026-12-03-optional-enhancements-program-design.md)。
