# Proposal

## Why

SRS F-IMG-04 要求大图加载不得长时间阻塞 UI，并用 Web Workers 做解码/预处理。当前任务媒体在主线程经 blob URL + `FabricImage.fromURL` 解码，大图会卡顿。

## What Changes

- 新增 image decode Worker：主线程鉴权 fetch 后将字节交给 Worker `createImageBitmap`，再回传 `ImageBitmap` 上 Fabric
- 任务媒体路径走 Worker；失败时回退现有 URL/`fromURL` 路径
- http(s) override / 外部 URL 本切片可继续主线程 `fromURL`

## Capabilities

### New Capabilities

- （无）

### Modified Capabilities

- `web-annotator-bbox`: 任务媒体背景图解码经 Web Worker，满足大图不阻塞主线程的要求

## Impact

- **In scope:** `web/` only（Worker、封装、CanvasController、AnnotatorPage）
- **Out of scope:** `server/`；降采样；瓦片；Worker 内带 token 拉取；改标注几何
