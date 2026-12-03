# 设计：AnnoForge 1.0 硬化（OIDC / 掩膜画刷 / 管理后台 / 文档口径）

- 日期：2026-12-03
- 状态：用户确认「范围 C + 全部按推荐一次做完」
- 背景：可选增强 O2–O8 已归档，但 OIDC/掩膜/管理台仍带 starter/MVP 缺口；现按 **1.0 首发** 收口，不再交付半成品。

## 1. 目标与非目标

### 目标

1. **OIDC 1.0**：通用 OpenID Connect（discovery + authorization code + PKCE）；用 token/userinfo 取得真实 email；JIT 建/绑用户；签发本系统 JWT；未配置仍 501。
2. **像素掩膜 1.0**：标注页画布画刷（可调笔宽）绘制 → PNG → `ann_type: mask`；多边形分割保留。
3. **管理后台 1.0**：仅平台超管看到 `/admin` 导航；admin API 有单测；禁用用户后无法登录/使用现有会话策略与登录门禁一致。
4. **文档 1.0**：README、运维手册、backlog、相关 ADR 去掉「起步/MVP/半成品 callback」表述，改为 1.0 能力说明。

### 非目标

- 多 IdP 联邦、SAML、社交登录矩阵
- 生产 HA Alertmanager / PagerDuty
- OT/CRDT 共编（维持 ADR 0012）
- 掩膜导出到 COCO/RLE 全格式矩阵（可后续；1.0 保证存取与 UI）

## 2. 方案选择（推荐已采纳）

| 主题 | 备选 | 采纳 |
|------|------|------|
| OIDC | 单 IdP 硬编码 / 假 IdP+真客户端 / **通用 OIDC+PKCE+httpx mock 测** | 后者 |
| 掩膜 | 仅 PNG 上传 / **画布画刷+可选上传** / 服务端 brush API | 画布画刷为主，保留文件入口 |
| 管理台 | 仅文档说明 / **导航门禁+API 测+登录尊重 is_active** | 后者 |
| 推进 | 拆多 change / **一个 OpenSpec change 四能力** | 单 change，任务按切片 |

## 3. OIDC（discovery + code + PKCE）

### 行为

1. `GET /auth/oidc/login`：若缺 `ANNOFORGE_OIDC_ISSUER` / `CLIENT_ID` → 501。
2. 拉取 `{issuer}/.well-known/openid-configuration`（允许覆盖 authorize/token/jwks/userinfo URL 的设置项可选；1.0 默认用 discovery）。
3. 生成 `state` + PKCE `code_verifier` / `code_challenge`（S256）；将 `(state → verifier)` 短 TTL 存 Redis（不可用时退化为**签名 cookie**，但测试与默认路径优先 Redis）。
4. 302 到 IdP `authorization_endpoint`（`response_type=code`，`scope=openid email profile`，`code_challenge`）。
5. `GET /auth/oidc/callback`：校验 `state`；用 `code` + `code_verifier` + `client_secret`（若配置）换 token；优先 `id_token` 声明 `email`（可校验 `iss`/`aud`；JWKS 验签在 1.0 **尽力**：有 jwks_uri 则验；否则信任 TLS 下的 token 响应 + userinfo）。
6. 无 email → 422；按 email JIT：已存在则登录，否则建用户（随机不可用密码哈希）。
7. 签发 JWT，重定向 `WEB_PUBLIC_ORIGIN/login?oidc_token=…`（现有前端路径保持）。

### 测试

- 单元：mock discovery + token + userinfo；断言真实 email、拒绝缺 code/缺 email、未配置 501。

### ADR

- 修订 [0011](../../adr/0011-oidc-sso-optional.md)：删除「起步 callback」后果，改为完整 code 交换。

## 4. 像素掩膜画刷

### 行为

- Annotator（image）工具栏增加 **Mask brush** 模式：在 Fabric 上层或独立 overlay canvas 绘制（黑/白掩膜），笔宽可调；Clear / Commit。
- Commit：overlay → PNG b64 → `makeMaskAnnotation` 写入 store（与现有上传路径共用 payload 契约）。
- 保留 PNG 文件上传作为辅助。
- 更新 ADR 0009：Web 提供画刷 + 上传。

### 测试

- `maskBrush` 单测扩展：笔划/清空/导出尺寸；组件级尽量轻量（逻辑函数优先）。

## 5. 管理后台硬化

### 行为

- `AppLayout`：仅当当前用户 email ∈ 前端可知的超管列表 **或** 新增 `GET /api/v1/admin/me`（推荐，避免把邮箱列表下发）返回 `{ is_platform_admin: true }` 时显示 Admin 链；非超管访问 `/admin` 页显示无权限。
- 登录/鉴权：`is_active=false` 用户登录失败；已发 JWT 若在依赖里校验 `is_active` 则拒绝（与禁用语义一致）。
- API 单测：非超管 403；超管 list/patch；禁自己 422；禁用后登录失败。

## 6. 文档 1.0 口径

- README：LLM real 路径、OIDC、掩膜画刷、版本表述对齐 1.0。
- 运维手册：标题/范围改为「1.0 运维」；本地 Compose 仍可称为「本地开发拓扑」，避免「半成品」。
- backlog / completion notes：标注 1.0 hardening 完成项。
- `server/ml/README.md`：修正「LLM 始终 stub」过时句。

## 7. 验收

- `pytest` 含 OIDC mock + admin；`npm test` 含 mask brush；e2e 仍可 skip。
- 未配置 OIDC → 501；配置后路径有单测覆盖。
- 非超管 UI 无 Admin；超管可禁用用户。
- 文档无「OIDC 起步 callback / 仅 PNG 上传为唯一入口」类过时描述。

## 8. 实现顺序

1. OIDC 服务 + 测  
2. Admin API 测 + 登录 is_active + `/admin/me` + 导航  
3. Mask brush UI + 测  
4. 文档与 ADR  
