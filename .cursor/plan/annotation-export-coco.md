# annotation-export-coco 实现计划

> **OpenSpec 变更：** `openspec/changes/annotation-export-coco/`  
> **面向 Agent 执行者：** 必选子技能：subagent-driven-development 或 executing-plans。步骤使用复选框（`- [ ]`）语法以便跟踪。

**目标：** 在现有 annotations JSON 导出旁，新增服务端 COCO JSON 导出与 Settings 下载按钮。

**架构：** 新增 `GET …/export/coco` 加载图像任务 + 标注 + label schema，经纯函数 `coco_export` 辅助转换后返回 COCO 文档。Web 调用该端点并经现有 blob 辅助下载。

**技术栈：** FastAPI (`server/api`), React/Ant (`web/`), Vitest + pytest.

## 全局约束

- 仅改动 `server/api/` 与 `web/`；不涉及 `server/ml/`
- 不得变更 `/export/annotations` 契约
- 跳过 VOC/YOLO txt、图像 zip、RLE、width/height 探测
- 验证：`cd server/api && pytest`；`cd web && npm test && npm run build`

## 文件地图

| 路径 | 职责 |
|------|------|
| `server/api/app/services/coco_export.py` | 纯 COCO 构建器 |
| `server/api/app/api/routes/export.py` | 新增 coco 路由 |
| `server/api/tests/unit/test_coco_export.py` | 单元映射测试 |
| `server/api/tests/test_export_coco.py` | API 测试 |
| `web/src/api/export.ts` | `fetchCocoExport`, `cocoFilename` |
| `web/src/api/export.test.ts` | 文件名 / 路径测试 |
| `web/src/pages/ProjectSettingsPage.tsx` | COCO 下载按钮 |

---

### Task 1: COCO 转换器（TDD）

- [x] 单元测试 + `coco_export.py`
- [x] `pytest tests/unit/test_coco_export.py` PASS

### Task 2: 导出路由（TDD）

- [x] API 测试 + `GET …/export/coco`
- [x] `cd server/api && pytest` — 35 passed

### Task 3: Web 下载

- [x] `fetchCocoExport` / `cocoFilename` + Settings 按钮
- [x] `cd web && npm test && npm run build` PASS

### Task 4: 复选框

- [x] OpenSpec tasks + 本 plan 勾选

## 规格覆盖

| 能力 | 任务 |
|------------|-------|
| `annotation-export` | 1–2 |
| `web-export-ui` | 3 |