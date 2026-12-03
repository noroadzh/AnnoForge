# 设计：Wave 2 账号自助 + Wave 3 进度看板

## Wave 2 — 账号自助

- `PATCH /auth/me` — 更新 `display_name`
- `POST /auth/me/password` — `{current_password, new_password}`
- 页面 `/account` 含两个表单；顶栏导航入口

## Wave 3 — 项目进度看板

- `GET /projects/{id}/stats` — 按状态计数 + 按分派人（email）计数
- 页面 `/projects/:id/dashboard` — Ant Design Statistic / Table；项目详情入口

非目标：SSO、邮件重置密码、全组织分析。
