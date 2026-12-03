# Design

## Decisions
1. `resolve_video_frame_times(params)`：`times` > 采样展开 > None（poster）
2. `max_frames` clamp 1..30；默认 10
3. Worker 继续逐时刻 infer + stamp `t`
4. 图像任务收到采样 params 无影响（非 video 不解析）

## Non-Goals
自动测片长；并行多帧 GPU batch。
