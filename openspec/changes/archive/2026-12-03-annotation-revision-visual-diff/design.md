# Design

## Context

见 `proposal.md` Why。已有：`GET …/annotation-revisions`（含 `items_json`，字段 `payload`）、Restore、AnnotatorPage History 抽屉。设计文档：`docs/superpowers/specs/2026-12-03-annotation-revision-visual-diff-design.md`。

## Goals / Non-Goals

**Goals:**

- 客户端按标注 `id` diff：修订快照 vs 当前 store
- 几何叠画着色 + 非几何清单 + 退出对比
- Vitest 锁住 diff 纯函数

**Non-Goals:**

- 新 HTTP compare API、双画布、任意两版互比
- 改 `server/api` 持久化或 ML

## Decisions

1. **前端纯 diff，无新路由**  
   - 备选：后端 compare → MVP 过重；列表已有全量快照。

2. **对比基准 = 选中修订 vs 当前画布**  
   - 备选：vs 上一版 / 任意两版 → 延后。

3. **叠画仅 bbox / polygon / segmentation；其它类型清单**  
   - 备选：全类型叠画 → 非几何难表达。

4. **颜色：绿=仅修订有，红=仅当前有，琥珀=同 id 几何变**  
   - UI 附简短图例；`GEOM_EPS = 1e-3`。

5. **diff 模式只读（或禁用会改草稿的工具）**  
   - 退出后恢复当前编辑态与默认样式；不把 diff 样式写入保存。

6. **`fromRevisionItem`**：快照 `payload` → 与 `fromApiItem` 兼容的内存项。

## Risks / Trade-offs

- [大图多项叠画卡顿] → 仅 diff 相关项重绘；必要时限流  
- [id 不稳定导致误判增删] → 以服务端稳定 id 为准；文档说明  
- [用户误以为对比已改库] → 明确「退出对比」与 Restore 分离  

## Migration Plan

纯前端；无迁移。回滚：去掉对比入口与 diff 模式即可。

## Open Questions

无（容差与颜色已在设计文档钉死）。
