# 任务协作采用 soft lock

- 状态：Accepted（终结决议见 [0012](./0012-soft-lock-no-ot.md)）
- 日期：2026-12-03

## 背景

SRS F-COL-02：多人同任务冲突可用锁或 OT。OT 成本高；产品化优先派工与质检闭环。

## 决策

采用 **soft exclusive lock**（带 TTL / 心跳或过期释放），经 API + WebSocket 提示占用；**不做 OT / CRDT**。

## 后果

- 利：实现可控，满足互斥编辑  
- 弊：非实时共编；锁过期或异常断线需依赖 TTL 回收  
