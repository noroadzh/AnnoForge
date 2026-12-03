# 可选增强 O2–O8 完成说明

- 日期：2026-12-03
- 状态：已验证、归档、推送；随后 **1.0 硬化** 见 [`2026-12-03-v1-hardening-oidc-mask-admin-design.md`](./2026-12-03-v1-hardening-oidc-mask-admin-design.md)

## 交付摘要

| 切片 | 关键落点 |
|------|----------|
| O2 | Playwright smoke（含 annotator）；Vitest 排除 `e2e/**` |
| O3 | 邮件 console/SMTP；指派/质检 |
| O4 | `/admin` + platform admin emails（1.0 补导航门禁 + `/admin/me`） |
| O5 | LLM real + ADR 0010 |
| O6 | `ann_type: mask`（1.0 补画布画刷） |
| O7 | OIDC（1.0 完整 PKCE，不再伪造邮箱） |
| O8 | ADR 0012 不做 OT |

## 归档

O2–O8 在 `openspec/changes/archive/2026-12-03-*`；1.0 硬化变更：`openspec/changes/v1-hardening-oidc-mask-admin/`。
