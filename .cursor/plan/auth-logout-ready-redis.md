# auth-logout-ready-redis 实现计划

> **OpenSpec:** `openspec/changes/auth-logout-ready-redis/`  
> **面向 Agent 执行者：** 必选子技能：subagent-driven-development 或 executing-plans。步骤使用复选框（`- [ ]`）语法以便跟踪。

**目标：** `POST /auth/logout`、Web 登出清 token；`/ready` 探测 Redis（DB 正常时 Redis 不可用则 `degraded`）。

## 步骤

- [x] API logout + `/ready` Redis 探测
- [x] Web 登出调用 + 文档
- [x] 归档