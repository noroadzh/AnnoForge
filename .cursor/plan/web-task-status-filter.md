# web-task-status-filter Implementation Plan

> **OpenSpec change:** `openspec/changes/web-task-status-filter/`  
> **For agentic workers:** REQUIRED SUB-SKILL: subagent-driven-development or executing-plans.

**Goal:** Project task list status filter + inline status PATCH.

**Architecture:** Thin API/store extensions; ProjectDetailPage Selects; no server changes.

**Tech Stack:** Existing React/Ant/Zustand.

## Global Constraints

- `web/` only
- Statuses: `ready | in_progress | submitted | accepted | rejected`
- Verify: `cd web && npm test && npm run build`

## File map

| Path | Role |
|------|------|
| `web/src/types/task.ts` | `TASK_STATUSES` |
| `web/src/api/tasks.ts` | list query + patch |
| `web/src/api/tasks.test.ts` | query helper tests |
| `web/src/stores/taskStore.ts` | filter + updateStatus |
| `web/src/stores/taskStore.test.ts` | store tests |
| `web/src/pages/ProjectDetailPage.tsx` | UI |
| `web/README.md` | note filter/status |

---

### Task 1: API + store (TDD)

- [x] `buildListTasksPath` / list with status; `updateTaskStatus`
- [x] Store `loadForProject(id, status?)` + `updateStatus`
- [x] Tests green

### Task 2: UI

- [x] Filter + Status Selects
- [x] `npm test` + `npm run build`

### Task 3: Docs + checkboxes

- [x] README; tick tasks

## Spec coverage

| Capability | Tasks |
|------------|-------|
| `web-project-nav` | 1–2 |
