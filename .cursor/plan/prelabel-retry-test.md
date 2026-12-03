# prelabel-retry-test 实现计划

> **说明：** 缺口补齐：`POST /prelabel-jobs/{id}/retry` 的 API 测试（无 OpenSpec，仅测试）。  
> **面向 Agent 执行者：** 必选子技能：subagent-driven-development 或 executing-plans。步骤使用复选框（`- [ ]`）语法以便跟踪。

**目标：** 为失败后重试预标注任务补充 pytest 覆盖。

## 步骤

- [x] 在 `tests/test_prelabel.py` 新增 `test_prelabel_retry_after_failure`
- [x] 运行 pytest；commit