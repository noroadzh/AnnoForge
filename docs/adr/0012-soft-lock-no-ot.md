# 协作冲突策略最终采用 soft lock（不做 OT）

- 状态：Accepted（终结 0007）
- 日期：2026-12-03
- 取代：[0007](./0007-task-soft-lock.md) 中「未来可做 OT」的开放解读

## 背景

可选增强 O8 评估 OT/CRDT。成本与产品优先级仍不支持同任务共编。

## 决策

**永久采用 soft exclusive lock**（含列表徽标、admin 强解、WS `task.lock`）。**明确不做 OT/CRDT** 共编。第二人只读 + 刷新既有事件即可。

## 后果

- 利：边界清晰，避免半成品 OT  
- 弊：无真正共编；若未来必须 OT，需新 ADR 推翻本决议  
