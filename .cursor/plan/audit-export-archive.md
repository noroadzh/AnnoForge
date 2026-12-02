# audit-export-archive Implementation Plan

> **OpenSpec:** `openspec/changes/audit-export-archive/`

**Goal:** Append-only audit for export + archive (F-AUTH-03 thin).

## Files

- `app/db/models/audit_event.py`
- alembic migration
- `app/services/audit_service.py`
- hooks in export.py + project_service.update_status
- `tests/test_audit_export_archive.py`

---

- [ ] implement + test
- [ ] tick
