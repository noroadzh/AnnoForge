# Proposal

## Why

视频预标仅抽第 0 帧且候选无 `payload.t`，与播放器当前位置脱节，结果会在所有帧显示。

## What Changes

- 标注页对 video 传 `params.times: [currentTime]`
- Worker/ffmpeg 按时刻抽帧；候选几何 stamp `t`
- 无 `times` 时保持 poster/第 0 帧兼容
- **Out of scope：** 均匀采样、改 ML 契约、音频预标、`server/ml` 适配器逻辑

## Capabilities

### New Capabilities

- （无）

### Modified Capabilities

- `prelabel-jobs`：视频支持按 `params.times` 抽帧并 stamp `t`
- `web-prelabel-ui`：视频 Run prelabel 携带当前播放时刻

## Impact

- **In scope：** `server/api`（infer input + worker 持久化）、`web/`（prelabel params）
- **Out of scope：** `server/ml` 模型实现
