# 设计：完整日志（系统日志 + 操作审计加厚）

- 日期：2026-12-03
- 状态：用户确认（范围 C；超管可查；Postgres + 保留天数）
- 对照：现有 `audit_events` + `/projects/{id}/audit-events` + 项目设置 Audit 页

## 1. 目标

1. **系统运行/错误日志**：结构化写入 PostgreSQL，平台超管可筛选查询；仍同时 stdout。
2. **操作审计加厚**：登录成功/失败、用户禁用、预标注失败、OIDC 失败等写入既有 `audit_events`（或全局 actor 场景用 `project_id` 可空 / 系统项目约定——见下）。
3. 非目标：Loki/ELK、全量 DEBUG 入库、普通用户查全局日志、OT。

## 2. 系统日志

### 表 `system_logs`

| 列 | 说明 |
|----|------|
| id | UUID PK |
| created_at | timestamptz |
| level | DEBUG/INFO/WARNING/ERROR/CRITICAL |
| logger | logger name |
| message | text |
| service | `api`（1.0；ml 可选后续 HTTP 上报） |
| request_id | optional str |
| extra_json | optional dict |

### 写入

- Python `logging.Handler` 异步或同步写入（1.0：同步短事务 / 或队列批量；优先 **同步 + try/except 吞失败**，避免日志拖垮请求）。
- 最低级别：`ANNOFORGE_SYSTEM_LOG_MIN_LEVEL`（默认 `INFO`）。
- 保留：`ANNOFORGE_SYSTEM_LOG_RETENTION_DAYS`（默认 `14`）；列表查询前或启动时删过期行。

### API / UI

- `GET /api/v1/admin/system-logs?level=&q=&limit=` — `require_platform_admin`
- `/admin` 增加 System logs 表格（级别、关键字、刷新）

### ML

- 1.0 仅 **api** 入库；ml 继续 stdout（文档说明）。避免跨服务直连业务库。

## 3. 审计加厚

在现有 `AuditService.record` 上增加：

| action | 时机 |
|--------|------|
| `auth.login_ok` | 密码登录成功 |
| `auth.login_fail` | 密码登录失败（metadata 含 email，无密码） |
| `auth.oidc_fail` | OIDC callback 失败路径（可记录） |
| `user.disable` / `user.enable` | 平台超管改 `is_active` |
| `prelabel.fail` | 预标注 job 失败落库时 |

`project_id`：登录类可为 **NULL**（扩展列 nullable）；列表 API 仍按项目查的不变。平台超管系统审计可另开 `GET /admin/audit-events` 查 `project_id IS NULL` 或全部——1.0 最小：登录/禁用写入 `project_id=null`，超管在 System logs 旁或 Admin「Security audit」列表全局审计（limit）。

**推荐 1.0：**  
- `project_id` 改为可空  
- `GET /api/v1/admin/audit-events` 列全局审计（超管）  
- 项目 Audit 页逻辑不变（只列本项目）

## 4. 验收

- pytest：handler 写入可查；登录失败产生 audit；超管 list system-logs；非超管 403  
- web：Admin 可见 System logs  
- 运维手册补一节日志查询  

## 5. 顺序

1. migration + model + settings  
2. logging handler + retention  
3. admin system-logs API + tests  
4. audit widen + admin global audit API  
5. Admin UI  
6. docs / SRS 一句  
