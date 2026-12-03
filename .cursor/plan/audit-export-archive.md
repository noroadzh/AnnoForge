# audit-export-archive 实现计划

> **OpenSpec:** `openspec/changes/audit-export-archive/`

**目标：** 导出与归档的仅追加审计（F-AUTH-03 精简版）。

## 文件

- `app/db/models/audit_event.py`
- alembic migration
- `app/services/audit_service.py`
- hooks in export.py + project_service.update_status
- `tests/test_audit_export_archive.py`

---

- [ ] 实现 + 测试
- [ ] 勾选