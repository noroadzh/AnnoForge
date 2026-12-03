# prelabel-non-image 实现计划

> **OpenSpec：** `openspec/changes/prelabel-non-image/`

**目标：** F-ML-04 非图像预标注路径。

## 文件

- `server/api/app/services/prelabel_infer_input.py`
- `server/api/workers/tasks_prelabel.py`
- `server/api/tests/unit/test_prelabel_infer_input.py`
- `server/api/tests/test_prelabel.py` (text path)

## 步骤

- [x] TDD 辅助
- [x] Worker + 测试
- [x] 验证；归档；推送