# task-prelabeled-status 实现计划

> **OpenSpec：** `openspec/changes/task-prelabeled-status/`

**目标：** F-PRJ-03 — 预标注成功后任务进入 `prelabeled` 状态 + 筛选。

## 文件

- `server/api/app/services/task_service.py`
- `server/api/workers/tasks_prelabel.py`
- `server/api/tests/test_prelabel.py` (+ filter test)
- `web/src/types/task.ts`

## 步骤

- [x] 失败测试：作业完成后期望 prelabeled
- [x] 实现 ALLOWED + worker
- [x] Web 常量
- [x] 验证；归档；提交/推送