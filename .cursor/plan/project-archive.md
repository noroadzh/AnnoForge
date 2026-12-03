# project-archive 实现计划

> **OpenSpec 变更：** `openspec/changes/project-archive/`

**目标：** 通过 status 软归档项目（F-PRJ-01）。

**架构：** PATCH status；默认列表排除已归档；管理员在 Settings 中归档。

## 文件映射

| 路径 | 职责 |
|------|------|
| project schemas/routes/service/repo | PATCH + list filter |
| tests/test_project_archive.py | API |
| web api/projects + store + Settings | UI |

---

- [ ] API
- [ ] Web
- [ ] checkboxes