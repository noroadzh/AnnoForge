# prelabel-fail-ws 实现计划

> **OpenSpec:** `openspec/changes/prelabel-fail-ws/`

**目标：** 广播 prelabel.done 失败事件（F-COL-01 打磨）。

## 文件

- `server/api/workers/tasks_prelabel.py`
- `server/api/tests/test_prelabel.py`

## 步骤

- [x] 失败路径广播 + 在 media-missing 测试中断言
- [x] verify; archive; commit/push