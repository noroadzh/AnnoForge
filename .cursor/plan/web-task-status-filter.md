# web-task-status-filter 实现计划

> **OpenSpec 变更：** `openspec/changes/web-task-status-filter/`  
> **面向 Agent 执行者：** 必须子技能：subagent-driven-development 或 executing-plans。

**目标：** 项目任务列表状态筛选 + 行内状态 PATCH。

**架构：** 薄 API/store 扩展；ProjectDetailPage Select；不改服务端。

**技术栈：** 现有 React/Ant/Zustand。

## 全局约束

- 仅 `web/`
- 状态：`ready | in_progress | submitted | accepted | rejected`
- 验证：`cd web && npm test && npm run build`

## 文件地图

| Path | 职责 |
|------|------|
| `web/src/types/task.ts` | `TASK_STATUSES` |
| `web/src/api/tasks.ts` | list query + patch |
| `web/src/api/tasks.test.ts` | query helper tests |
| `web/src/stores/taskStore.ts` | filter + updateStatus |
| `web/src/stores/taskStore.test.ts` | store tests |
| `web/src/pages/ProjectDetailPage.tsx` | UI |
| `web/README.md` | 说明 filter/status |

---

### Task 1：API + store（TDD）

- [x] `buildListTasksPath` / 按 status 列表；`updateTaskStatus`
- [x] Store `loadForProject(id, status?)` + `updateStatus`
- [x] 测试通过

### Task 2：UI

- [x] 筛选 + Status Select
- [x] `npm test` + `npm run build`

### Task 3：文档 + checkboxes

- [x] README；勾选 tasks

## 规格覆盖

| Capability | 任务 |
|------------|-------|
| `web-project-nav` | 1–2 |