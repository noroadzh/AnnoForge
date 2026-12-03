# audit-log-read 实现计划

> **OpenSpec:** `openspec/changes/audit-log-read/`  
> **面向 Agent 执行者：** 必选子技能：subagent-driven-development 或 executing-plans。步骤使用复选框（`- [ ]`）语法以便跟踪。

**目标：** 管理员可在产品内查阅审计事件（`GET /projects/{id}/audit-events`）及 Settings 审计 Tab。

## 文件

- `server/api/app/services/audit_service.py`, `api/routes/audit.py`, schemas
- `server/api/tests/test_audit_export_archive.py`
- `web/src/api/audit.ts`, `ProjectSettingsPage.tsx`

## 步骤

- [x] API TDD
- [x] Web 审计 Tab
- [x] 归档 + push