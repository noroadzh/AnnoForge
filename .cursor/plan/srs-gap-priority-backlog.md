# SRS 缺口优先级 backlog

> 对照：`docs/02-需求与设计/需求规格说明.md`  
> 更新：2026-12-03（可选增强 O1–O8 已验证、归档、提交）

## 基线 / 工作室（已交付）

| 区块 | 状态 |
|------|------|
| F-AUTH / F-PRJ / F-IMG / F-ML / F-COL-01 / F-UX | 基线 DONE |
| F-VID / F-TXT / F-AUD / F-LLM UI | MVP + 工作室加深 DONE |
| F-COL-02 | soft lock DONE；**OT 正式否决见 ADR 0012** |
| M0–M4 | DONE |

## 可选增强程序

| # | 切片 | 状态 | 备注 |
|---|------|------|------|
| O1 | Alertmanager | DONE | `archive/2026-12-03-obs-alertmanager` |
| O2 | Playwright E2E smoke | DONE | `archive/2026-12-03-e2e-smoke-playwright`；spec `web-e2e-smoke` |
| O3 | 邮件通知 | DONE | `archive/2026-12-03-email-notifications`（skip-specs；见实现/ADR 文档） |
| O4 | 全局管理后台 | DONE | `archive/2026-12-03-platform-admin-console` |
| O5 | 真 LLM | DONE | ADR [0010](../../docs/adr/0010-llm-preference-real.md)；`archive/2026-12-03-llm-preference-real` |
| O6 | 像素掩膜 | DONE | ADR [0009](../../docs/adr/0009-pixel-mask-png.md)；`archive/2026-12-03-pixel-mask-brush` |
| O7 | SSO OIDC | DONE | ADR [0011](../../docs/adr/0011-oidc-sso-optional.md)；`archive/2026-12-03-oidc-sso` |
| O8 | 不做 OT | DONE | ADR [0012](../../docs/adr/0012-soft-lock-no-ot.md)；`archive/2026-12-03-soft-lock-no-ot-final` |

设计：[`docs/superpowers/specs/2026-12-03-optional-enhancements-program-design.md`](../../docs/superpowers/specs/2026-12-03-optional-enhancements-program-design.md)。
