# Design

## Context

见 proposal；详见 `docs/superpowers/specs/2026-12-03-video-prelabel-current-frame-design.md`。现有 `extract_poster_frame` 无 seek。

## Goals / Non-Goals

**Goals:** 当前帧预标 + `payload.t`；兼容无 times。  
**Non-Goals:** 多帧采样 UI、ML schema 变更。

## Decisions

1. `params.times: number[]`（秒）；本轮 UI 只发长度 1。  
2. `extract_frame_at(bytes, t)`：ffmpeg `-ss t`；`t<=0` 可走 poster。  
3. Worker 对每个 t：抽帧 → infer → 写候选时给几何 payload 加 `t`。  
4. Web：`createPrelabelJob` / store `start` 支持可选 `params`。

## Risks / Trade-offs

- [无 ffmpeg] → 与现有一致报错  
- [大视频整文件进内存] → 沿用现有 16MB 上限，本轮不改  

## Open Questions

无。
