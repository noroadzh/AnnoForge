# 设计：视频预标 — 当前帧

- 日期：2026-12-03
- 状态：按用户「一律推荐、勿再选择」自动确认
- 后续切片（推荐序，本变更不做）：均匀采样；WS 在线提示；审计加宽

## 目标

视频任务「Run prelabel」按标注页播放器 **currentTime** 抽一帧推理，候选几何写入 **`payload.t`**，以便时间轴过滤只显示该帧附近结果。

## 非目标

- 均匀采样 / 区间多帧（下一切片）
- 改 ML 适配器契约（仍 `image_b64`）
- 音频预标、真 LLM、OT

## 方案

1. **Web**：`modality === video` 时 `start` 传 `params: { times: [currentTime] }`（秒）。
2. **API worker**：读 `params.times`；对每个时刻 ffmpeg `-ss` 抽帧 → `build_infer_input` / 等价；多次或一次多 `inputs` 调 ML；持久化候选时几何 **stamp `t`**。
3. **缺省**：无 `times` 时保持现有「第 0 帧 / poster」行为（兼容批量预标）。
4. **上限**：单次 job `times` 长度本轮固定 **1**（当前帧）；采样切片再放宽。

## 验收

- 视频 scrub 到 t 再 Run → 候选带 `t`，滤镜只在附近可见  
- 图像任务不受影响  
- 单元测：抽帧 seek / stamp `t`；web 传 params  

## 推荐序（总）

1. **本变更** 当前帧预标  
2. 均匀采样（可选下一 OpenSpec）  
3. WS 在线/占用提示  
4. 审计面加宽  
