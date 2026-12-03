# Proposal

## Why

当前帧预标已交付；批量视频仍需按间隔采样多帧，否则 F-ML-04/F-VID 深度不足。

## What Changes

- API：`interval_sec`/`max_frames`/`t_start`/`t_end` 展开为时刻列表
- Web：Sample prelabel + 批量默认采样参数
- **Out of scope：** ffprobe 时长探测、改 ML

## Capabilities

### Modified Capabilities
- `prelabel-jobs`：均匀采样参数
- `web-prelabel-ui`：采样入口

## Impact
`server/api`、`web/`；不改 `server/ml`
