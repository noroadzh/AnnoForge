# web-image-decode-worker 实现计划

> **OpenSpec 变更：** `openspec/changes/web-image-decode-worker/`  
> **面向代理工作者：** 必选子技能：subagent-driven-development 或 executing-plans。

**目标：** 在 Web Worker 中经 `createImageBitmap` 解码任务媒体背景字节，再从转移的 `ImageBitmap` 设置 Fabric 背景（F-IMG-04）。

**架构：** 主线程认证 fetch → Worker 解码 → 转移 bitmap → canvas 绘制 → FabricImage；URL override 仍走 `fromURL`；失败则回退。

**技术栈：** Vite module Worker、Fabric 7、Vitest。

## 全局约束

- 仅 `web/`；无 `server/`
- 无降采样/瓦片；Worker 侧不做认证 fetch
- 验证：`cd web && npm test && npm run build`

## 文件映射

| 路径 | 职责 |
|------|------|
| `web/src/workers/imageDecode.worker.ts` | `createImageBitmap` Worker |
| `web/src/features/annotation/imageDecode.ts` | Facade + protocol |
| `web/src/features/annotation/imageDecode.test.ts` | Unit tests (mock Worker) |
| `web/src/features/annotation/imageUrl.ts` | Expose blob for task-media |
| `web/src/features/annotation/CanvasController.ts` | `string \| ImageBitmap` background |
| `web/src/pages/AnnotatorPage.tsx` | Wire decode + fallback + fit |

---

### 任务 1：Worker + facade（TDD）

- [x] 测试 + worker + `decodeImageBitmap`

### 任务 2：背景路径

- [x] BackdropHandle 上 Blob；CanvasController bitmap→canvas；AnnotatorPage 接入
- [x] `npm test` 46 passed；`npm run build` OK（worker chunk 已产出）

### 任务 3：勾选

- [x] OpenSpec + 本 plan 已勾选

## 规格覆盖

| 能力 | 任务 |
|------------|-------|
| `web-annotator-bbox` | 1–2 |