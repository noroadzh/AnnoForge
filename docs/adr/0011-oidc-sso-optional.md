# 可选 OIDC SSO 与本地 JWT 并存

- 状态：Accepted（修订 0006；**1.0 完整授权码流**）
- 日期：2026-12-03
- 相关：[0006](./0006-jwt-local-auth.md)

## 背景

企业 SSO；本地邮箱密码仍需保留。

## 决策

保留本地 JWT。配置 `ANNOFORGE_OIDC_*` 后启用标准 **OpenID Connect**：discovery、authorization code、**PKCE (S256)**、token 兑换、从 id_token / userinfo 取 email，JIT 建或匹配本地用户后签发本系统 JWT。未配置时 `/auth/oidc/*` 返回 501。

## 后果

- 利：可对接 Keycloak / Auth0 / Google 等通用 OIDC IdP  
- 弊：依赖 IdP 可用性与时钟；JWKS 验签失败时回退 userinfo（仍经 TLS）
