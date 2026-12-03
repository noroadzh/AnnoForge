# 本地账号 + JWT 认证

- 状态：Accepted（可选 OIDC 见 [0011](./0011-oidc-sso-optional.md)）
- 日期：2026-12-03

## 背景

SRS 开放问题：首期登录用本地账号还是企业 SSO。主 API 已实现邮箱/密码注册登录。

## 决策

- **首期**：本地账号（email + password hash）+ **Bearer JWT** 访问受保护路由；不采用服务端 Session cookie 作为主方案。
- **企业 SSO**（OIDC/SAML 等）不在本基线；账号自助（改资料/改密）已交付，SSO 另开变更。

## 后果

- 利：实现简单，与 FastAPI 无状态水平扩展一致  
- 弊：无企业 IdP 单点登录；需自管密码策略与吊销（后续可加 refresh / denylist）  
