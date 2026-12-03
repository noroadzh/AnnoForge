# web-video-annotator 规格

## 目的

允许标注员对 video 任务进行 scrub、冻结帧，并绘制带有该时间戳标签的几何标注。

## 需求

### 需求: 用户可 scrub 视频并标注当前帧
Web 应用应为 video modality 任务提供视频标注器，支持播放/scrubbing 及在当前帧上的几何工具。

#### 场景: 在时间 t 标注
- **当** 用户 seek 到某一时间、绘制 bbox 并保存
- **则** 标注 payload 包含该 time，并在该 scrub 位置重新加载时带有该形状

### 需求: 按 scrub 时间筛选带帧标签的形状
Web 应用应显示 time 接近当前 scrub 位置的几何标注（并可隐藏其他标注）。

#### 场景: seek 后显示匹配形状
- **当** 用户 seek 到此前已标注时间附近
- **则** 画布上可见为该 time 标记的形状

### 需求: 标注器可标记视频时间区间
Web 视频标注器应允许创建带 start 与 end times（秒）及 label id 的 `video_span` 标注，与其他任务标注一并持久化。

#### 场景: 在当前 scrub 范围添加 span
- **当** annotator 设置 start/end 并添加 span
- **则** 本地标注中出现 video_span 项，并在保存时包含