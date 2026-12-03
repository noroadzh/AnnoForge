# 设计：工作室级加深 — 多模态交互 + 协作锁 UX

- 日期：2026-12-03
- 状态：用户确认 §1–§3（选项 5：1→2→3→4 连做）
- 背景：M3 MVP（视频/文本/音频/LLM UI + soft lock）已交付；本变更是 **深度**，非从零选型。协作仍遵守 [ADR 0007](../../adr/0007-task-soft-lock.md)（soft lock，不做 OT）。

## 1. 总路线与边界

四个独立 OpenSpec × `.cursor/plan` 切片，顺序固定：

| # | 切片 | 用户价值 | 主要落点 | 明确不做 |
|---|------|----------|----------|----------|
| 1 | 文本划词建 span | 鼠标划词 → `span` | `TextAnnotator` + `textPayload` | 嵌套实体 / 关系 |
| 2 | 音频波形拖选 | 波形拖选 → `audio_span` | `AudioAnnotator` | 语谱图 / ASR |
| 3 | 视频时间轴 / span | 轴上显示/拖 `video_span`；帧步进 | `AnnotatorPage` + video helpers | 多物体跟踪轨 |
| 4 | 协作锁 UX | 列表锁徽标；admin 强解 | locks API + ProjectDetail / MyTasks | OT / 光标共编 |

- 数据契约沿用现有 `ann_type` + `payload`；切片 1–3 优先纯 `web/`。
- 切片 4 可扩展 lock API（force unlock）。
- **整包非目标：** 真 LLM、OT/CRDT、像素掩膜、SSO、邮件。

推荐执行方式：每刀单独 propose → plan → apply → archive；本文件为总设计，切片 1 详设如下；2–4 开刀时可用短 delta 设计或回链本节。

## 2. 切片 1 — 文本划词建 span（本迭代实现范围）

### 2.1 目标

在正文上拖选一段字符，用当前 `labelId` 生成：

```json
{ "ann_type": "span", "label_id": "<label>", "payload": { "start": N, "end": M }, ... }
```

`start`/`end` 为与现有手动输入及 `text.slice` 一致的 **UTF-16 码元偏移**（JS string index）。

### 2.2 交互

1. 正文区可划选；`readOnly` 时禁止新增。
2. 松手后若选区非空且落在正文容器内：提供 **Add span from selection**（当前 label）；不强制浮层。
3. 已有 span 在正文内浅色高亮（按 `[start,end)` 切段渲染）；列表与 Remove 保留。
4. 手动 start/end Input **保留**（无障碍 + 兼容现测）。

### 2.3 实现要点

- 纯前端：`web/src/features/annotation/TextAnnotator.tsx`、`textPayload.ts`（及测试）。
- 新增纯函数：`offsetsFromSelection`（基于 `Selection`/`Range` 相对正文根节点）；`splitTextBySpans`（高亮切段，重叠时稳定排序、越界夹紧）。
- 正文为单一可选择容器（`pre-wrap`）；高亮分段不得破坏 offset 语义。
- 不改 `server/` schema / API。

### 2.4 错误处理

- 选区在正文外或长度为 0 → 忽略。
- `end > text.length` 或 `end <= start` → 与现 `addSpan` 一致：拒绝写入。

### 2.5 验收

- 划词 → Add → 列表出现正确 offsets 与摘录。
- Save 仍走现有 annotations API。
- `readOnly` 不调用 `onChange` 新增。
- 现有 `textPayload` 单测不回归。

### 2.6 测试

- 单元：`offsetsFromSelection`（空选、简单选区）；`splitTextBySpans`（无重叠、夹紧）。
- 逻辑：划词路径等价于给定 offsets → `makeSpan`；`readOnly` 守卫。

## 3. 后序切片预告（不在切片 1 实现）

### 3.1 音频波形拖选

- Canvas 波形上 pointer down/move/up → `[t0, t1)` 秒 → `makeAudioSpan`。
- 保留数字 start/end；`readOnly` 禁用拖选。

### 3.2 视频时间轴 / span

- 简易时间轴显示 `video_span`；支持拖改端点或整段平移（最小可用即可）。
- 左右箭头帧步进（固定 Δt，如 1/30s，或可配置常数）。
- 现有 scrub + 帧几何 + `payload.t` 保留。

### 3.3 协作：列表锁徽标 + admin 强解

- 任务列表展示占用者（轮询 GET lock 或复用 WS `task.lock` 缓存）。
- `DELETE /api/v1/tasks/{id}/lock` 增加 admin force（或 `?force=1`）；持锁人/Annotator 收到释放提示并可只读。
- **不做 OT**（ADR 0007）。

## 4. 风险

- 高亮 DOM 与 `Range` 偏移不一致 → 用「逻辑纯文本 + 分段渲染」或划词时只读 `text` 字符串映射，单测锁死。
- 切片 3 时间轴易膨胀 → 严格 YAGNI：一条轴 + span 块，不做多轨。
