# ml-sam-segment 实现计划

> **OpenSpec 变更：** `openspec/changes/ml-sam-segment/`  
> **面向 Agent 执行者：** 必选子技能：subagent-driven-development 或 executing-plans。

**目标：** 新增 `sam-segment` ML 适配器（由 image_b64 生成桩 polygon）并暴露给 Web 模型 fallback/列表。

**架构：** 镜像 YOLO 适配器模式；输出 `ann_type: polygon`；复用现有 worker `image_b64` 与 Web models Select。

**技术栈：** `server/ml` FastAPI adapters；现有 prelabel UI。

## 全局约束

- 主要在 `server/ml`；少量 `web/` fallback 更新
- CI 不依赖真实 SAM 权重
- 验证：`cd server/ml && pytest`；`cd web && npm test && npm run build`

## 文件地图

| 路径 | 职责 |
|------|------|
| `server/ml/app/adapters/sam.py` | SamSegmentAdapter |
| `server/ml/app/adapters/registry.py` | register |
| `server/ml/pyproject.toml` | optional `[sam]` |
| `server/ml/tests/unit/test_sam_adapter.py` | unit |
| `server/ml/tests/test_infer.py` | API |
| `server/ml/README.md` | docs |
| `web/src/types/prelabel.ts` | fallback models |
| related web tests if needed | |

---

### Task 1: ML 适配器（TDD）

- [x] 桩 polygon 测试 + 实现 + registry
- [x] `pytest` green

### Task 2: Web fallback

- [x] 将 sam-segment 加入 fallback
- [x] npm test/build

### Task 3: 文档 + 复选框

- [x] README；勾选 tasks

## 规格覆盖

| 能力 | 任务 |
|------------|-------|
| `ml-infer` | 1 |
| `web-prelabel-ui` | 2 |