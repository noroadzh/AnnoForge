# ml-yolo-prelabel 实现计划

> **OpenSpec 变更：** `openspec/changes/ml-yolo-prelabel/`  
> **面向 Agent 执行者：** 必选子技能：subagent-driven-development 或 executing-plans。

**目标：** 端到端 YOLO 形态预标注：媒体字节 → ML `yolo-detect`（真实或桩）→ 候选；Web 模型选择与重试。

**架构：** Worker 经 MediaService 读媒体，嵌入 `extra.image_b64`（16 MiB 上限），POST 至 ML。适配器在设置 `YOLO_WEIGHTS` 时用 ultralytics；否则按尺寸桩 bbox。API 代理 `/ml/models`。Web Select + Retry。

**技术栈：** 现有 FastAPI/Celery/MinIO-or-local media、ML adapters、React/Zustand/Ant。

## 全局约束

- 仅改动所列 `server/ml`、`server/api`、`web/`
- 无 SAM、presign、polygon、Compose GPU 强制
- CI 须在无 ultralytics 时通过
- 验证：
  - `cd server/ml && pytest`
  - `cd server/api && pytest`（至少 prelabel + ml models）
  - `cd web && npm test && npm run build`

## 文件地图

| 路径 | 职责 |
|------|------|
| `server/ml/app/adapters/yolo.py` | YoloDetectAdapter |
| `server/ml/app/adapters/registry.py` | register yolo |
| `server/ml/pyproject.toml` | optional `[yolo]` |
| `server/ml/tests/unit/test_yolo_adapter.py` | stub unit tests |
| `server/ml/tests/test_infer.py` | infer/models coverage |
| `server/api/workers/tasks_prelabel.py` | read media → b64 |
| `server/api/app/api/routes/ml_models.py` (or similar) | GET `/ml/models` |
| `server/api/app/api/router.py` | include router |
| `server/api/tests/test_ml_models.py` | proxy tests |
| `server/api/tests/test_prelabel.py` | worker/b64 behavior |
| `web/src/api/mlModels.ts` | list models |
| `web/src/api/prelabel.ts` | retry helper |
| `web/src/stores/prelabelStore.ts` | model + retry |
| `web/src/pages/AnnotatorPage.tsx` | Select / Retry UI |
| matching `*.test.ts` | Vitest |

---

### Task 1: ML 适配器（TDD）

- [x] 失败测试：小 PNG/JPEG b64 → bbox 随尺寸；无 b64 → error
- [x] 实现 adapter + registry；默认桩
- [x] 可选 `[yolo]` + weights 分支（CI 中若过重则不测）
- [x] `server/ml` 内 `pytest` green

### Task 2: API worker + 代理（TDD）

- [x] Worker 嵌入 `image_b64`；尺寸/读取失败 → job failed
- [x] `GET /api/v1/ml/models` 代理
- [x] 所触 API 测试 pytest green

### Task 3: Web UI（TDD）

- [x] Models 客户端 + fallback；用所选 model 创建 job；retry API
- [x] Annotator Select + 错误 + Retry
- [x] `npm test` + `npm run build`

### Task 4: 文档 + 复选框

- [x] README 说明；勾选 OpenSpec tasks

## 规格覆盖

| 能力 | 任务 |
|------------|-------|
| `ml-infer` | 1 |
| `prelabel-jobs` | 2 |
| `web-prelabel-ui` | 3 |