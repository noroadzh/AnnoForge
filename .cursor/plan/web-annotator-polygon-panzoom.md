# web-annotator-polygon-panzoom 实现计划

> **OpenSpec 变更：** `openspec/changes/web-annotator-polygon-panzoom/`  
> **面向代理工作者：** 必选子技能：subagent-driven-development 或 executing-plans。

**目标：** 图像标注器上多边形绘制/编辑/持久化 + 平移/缩放/适应；bbox 行为不变。

**架构：** 扩展 Fabric `CanvasController` 工具模式；加宽序列化；Annotator 工具 Radio + Fit。仅图像空间 payload。

**技术栈：** 既有 Fabric.js + React 标注器。

## 全局约束

- 仅 `web/`
- 多边形 payload `{ points: [[x,y],...] }` ≥3
- 缩放钳制约 0.1–8；Fit 不修改标注
- 验证：`cd web && npm test && npm run build`

## 文件映射

| 路径 | 职责 |
|------|------|
| `web/src/types/annotation.ts` | PolygonPayload + union |
| `web/src/features/annotation/ShapeSerializer.ts` | polygon ser/de |
| `web/src/features/annotation/ShapeSerializer.test.ts` | tests |
| `web/src/features/annotation/CanvasController.ts` | tools + viewport |
| `web/src/features/annotation/viewport.ts` (optional) | zoom clamp / fit math |
| `web/src/pages/AnnotatorPage.tsx` | tool UI + Fit |
| `web/README.md` | 文档化工具 |

---

### 任务 1：序列化（TDD）

- [x] PolygonPayload 辅助 + fromApi/toPut
- [x] 测试通过

### 任务 2：画布

- [x] 多边形 + 平移/缩放/适应 + 保留 bbox
- [x] 辅助函数测试

### 任务 3：UI + 验证

- [x] Annotator Radio + Fit
- [x] `npm test` + `npm run build`

### 任务 4：文档 + 勾选

- [x] README；勾选 tasks

## 规格覆盖

| 能力 | 任务 |
|------------|-------|
| `web-annotator-bbox` | 1–3 |