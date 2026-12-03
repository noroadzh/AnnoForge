# 可选 OIDC SSO 与本地 JWT 并存

- 状态：Accepted（修订 0006）
- 日期：2026-12-03
- 相关：[0006](./0006-jwt-local-auth.md)

## 背景

可选增强 O7：企业 SSO。

## 决策

保留本地邮箱密码 JWT。可选配置 `ANNOFORGE_OIDC_*` 启用 `/api/v1/auth/oidc/login` 与 callback；未配置时返回 501。本地账号路径不变。

## 后果

- 利：渐进启用 SSO  
- 弊：起步 callback 未做完整 code→token 交换，生产需补全  
