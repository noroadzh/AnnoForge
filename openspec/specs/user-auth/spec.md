# user-auth 规格

## 目的
让用户在主 API 注册与登录并获得 JWT，以便后续项目与标注 API 可识别调用者。

## 需求

### 需求：用户可使用邮箱与密码注册
系统应允许新用户使用唯一 email 与 password 注册，并持久化 password hash（永不明文存储）。

#### 场景：注册成功
- **当** 客户端向 register 端点提交有效且未使用的 email 与 password
- **则** 系统创建用户并返回包含 user id 与 email 的表示
- **并且** 不返回 password 或 password hash

#### 场景：重复 email 被拒绝
- **当** 客户端使用已存在的 email 注册
- **则** 系统响应表示 conflict 或校验失败的客户端错误

### 需求：用户可登录并获得 JWT
系统应校验 email/password 并返回可用于受保护路由的 bearer JWT。

#### 场景：登录成功
- **当** 客户端向 login 端点提交正确凭证
- **则** 响应包含 access token

#### 场景：无效凭证被拒绝
- **当** 客户端提交错误 password
- **则** 系统响应 unauthorized 或等效客户端错误

### 需求：当前用户端点要求认证
系统应暴露 current-user 端点：提供有效 JWT 时返回已认证用户。

#### 场景：携带有效 token 调用 me
- **当** 客户端以有效 bearer token 调用 me 端点
- **则** 响应包含该用户的 id 与 email

#### 场景：无 token 调用 me 被拒绝
- **当** 客户端在无有效 token 时调用 me 端点
- **则** 系统响应 unauthorized

### 需求：已认证客户端可登出
系统应暴露 `POST /api/v1/auth/logout`：接受有效 JWT 并返回成功，不要求服务端作废 token（无状态 JWT）。客户端应在登出后丢弃本地 token。

#### 场景：有效 token 登出
- **当** 已认证客户端 POST 到 logout
- **则** 响应表示成功

### 需求：用户可更新 display name
系统应允许已认证用户通过 `PATCH /auth/me` 更新 display_name。

#### 场景：更新 display name
- **当** 用户 PATCH display_name
- **则** `GET /auth/me` 返回新的 display_name

### 需求：用户可在提供当前密码时修改密码
当前 password 有效时，系统应允许修改 password。

#### 场景：修改 password 成功
- **当** 用户正确提交 current 与 new password
- **则** 后续登录可使用新 password

#### 场景：当前 password 错误
- **当** current_password 错误
- **则** API 返回 unauthorized

### 需求：可选 OIDC 授权码 + PKCE 登录
配置 `ANNOFORGE_OIDC_*` 后，系统应通过 discovery、authorization code 与 PKCE 完成 IdP 登录，解析 email，JIT 建或匹配用户，并重定向回 Web 附带本系统 JWT。未配置时返回 501。

#### 场景：未配置返回 501
- **当** issuer 或 client id 为空
- **则** `GET /auth/oidc/login` 返回 501

#### 场景：回调签发本地 JWT
- **当** callback 完成 token 兑换并得到 email
- **则** 本地用户存在或被创建，且重定向含 `oidc_token`

### 需求：停用用户不可密码登录
`is_active=false` 的用户使用正确密码登录时仍应被拒绝。

#### 场景：停用用户登录失败
- **当** 停用用户提交正确凭证到 `/auth/login`
- **则** API 返回 401