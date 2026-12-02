# project-archive Implementation Plan

> **OpenSpec change:** `openspec/changes/project-archive/`

**Goal:** Soft-archive projects via status (F-PRJ-01).

**Architecture:** PATCH status; default list excludes archived; Settings Archive for admins.

## File map

| Path | Role |
|------|------|
| project schemas/routes/service/repo | PATCH + list filter |
| tests/test_project_archive.py | API |
| web api/projects + store + Settings | UI |

---

- [ ] API
- [ ] Web
- [ ] checkboxes
