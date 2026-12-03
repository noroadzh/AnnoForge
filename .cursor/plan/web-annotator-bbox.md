# web-annotator-bbox 实现计划

> **OpenSpec 变更：** `openspec/changes/web-annotator-bbox/`  
> **面向代理工作者：** 必选子技能：使用 superpowers:subagent-driven-development（推荐）或 superpowers:executing-plans。

**目标：** 基于 Fabric.js 的图像 bbox 标注器，对接任务标注 API 的加载/保存及版本冲突处理。

**架构：** Annotator 页面承载 `CanvasController`；`ShapeSerializer` 映射 Fabric 矩形 ↔ `{ann_type,label_id,payload}`；`annotationStore` 持有 version/items/dirty/error；显式 Save PUT；409 → 重新加载 UX。图像来自 URL（media_key 若为 http(s)，否则 override/placeholder）。

**技术栈：** 既有 web 栈 + `fabric`；Vitest。

## 全局约束

- 仅 `web/`（+ docs/plan/openspec）；不改 `server/`
- 工具：仅 bbox；标签自由文本；无平移/缩放/多边形/上传/WS/预标注
- Payload：`{ x, y, w, h }` 图像坐标
- 验证：`cd web && npm test && npm run build`

## 文件映射

| 路径 | 职责 |
|------|------|
| `web/src/features/annotation/ShapeSerializer.ts` | DTO ↔ Fabric |
| `web/src/features/annotation/CanvasController.ts` | Fabric 生命周期/工具 |
| `web/src/stores/annotationStore.ts` | version、加载、保存 |
| `web/src/api/annotations.ts` | GET/PUT 辅助 |
| `web/src/pages/AnnotatorPage.tsx` | UI 壳层 |
| `web/src/App.tsx` | 路由 |
| `web/src/pages/ProjectDetailPage.tsx` | 进入标注器链接 |

---

### 任务 1：依赖 + API

- [x] 安装 `fabric`；新增 `web/src/api/annotations.ts` + 类型
- [x] `npm install` OK

### 任务 2：序列化 + store（TDD）

- [x] 失败测试 → `ShapeSerializer` bbox 往返
- [x] 失败测试 → `annotationStore` 保存成功 / 409 设置冲突
- [x] `npm test` 通过

### 任务 3：画布 + 页面

- [x] `CanvasController`：背景图、矩形绘制模式、选中、Delete 键/按钮、`loadFromItems` / `exportItems`
- [x] `AnnotatorPage`：当前标签、图像 URL 字段、Save、冲突时 Reload
- [x] 路由 `/projects/:projectId/tasks/:taskId`；任务表 Name/ID → Link
- [x] `npm test && npm run build`

### 任务 4：文档 + OpenSpec 勾选

- [x] README 说明；勾选 `openspec/changes/web-annotator-bbox/tasks.md`

## 规格覆盖

| 需求 | 任务 |
|-------------|------|
| 打开标注器 + 图像 | 3 |
| 绘制/选中/删除带标签 bbox | 2–3 |
| 加载/保存 + 版本冲突 | 2–3 |

## 自检

- 无 server 媒体 API 范围
- 409 路径明确
- 符合 design 决策 1–6