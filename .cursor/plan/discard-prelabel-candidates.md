# discard-prelabel-candidates 实现计划

> **OpenSpec 变更：** `openspec/changes/discard-prelabel-candidates/`

**目标：** 显式丢弃预标注候选（F-ML-03）。

**架构：** 镜像 accept-prelabel；硬删除候选；Annotator 上的 Discard 按钮。

**技术栈：** 现有 FastAPI + React 技术栈。

## 全局约束

- 双侧 `server/api` + `web`；不改 ml
- 验证：api pytest；web npm test + build

## 文件地图

| 路径 | 职责 |
|------|------|
| `server/api/app/services/task_service.py` | `discard_prelabel` |
| `server/api/app/api/routes/tasks.py` | route |
| `server/api/app/api/schemas/task.py` | request schema reuse/add |
| `server/api/tests/test_discard_prelabel.py` | API tests |
| `web/src/api/prelabel.ts` | client |
| `web/src/pages/AnnotatorPage.tsx` | button |

---

- [ ] Task 1 API
- [ ] Task 2 Web
- [ ] Task 3 checkboxes