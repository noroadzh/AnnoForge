# 设计：视频预标 — 均匀采样

- 日期：2026-12-03
- 状态：按「一律推荐」自动确认（当前帧之后的下一刀）

## 目标

支持 `params.interval_sec` + `max_frames`（可选 `t_start`/`t_end`）对视频均匀抽帧预标，每帧几何 stamp `t`。显式 `params.times` 仍优先。

## 非目标

ffprobe 自动片长、真 LLM、音频预标、改 ML 契约。

## 参数

| 键 | 含义 |
|----|------|
| `times` | 若有则优先（兼容当前帧） |
| `interval_sec` | 采样间隔（秒） |
| `max_frames` | 默认 10，上限 30 |
| `t_start` | 默认 0 |
| `t_end` | 可选；超出则停止 |

## UI

- 标注页：增加 **Sample prelabel**（默认 interval=2, max_frames=10）
- 项目批量：对所选任务传同样默认采样参数（视频生效；图像忽略 times 生成）
