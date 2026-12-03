# Proposal

## Why

质检与回溯时只能 Restore 整版修订，无法一眼看到「相对当前改了哪些框」。History API 已返回完整快照，缺可视化对比。

## What Changes

- 图像标注页 History：对选中修订相对**当前画布**进入叠画对比模式（绿/红/琥珀）
- 非几何 `ann_type` 以增删改清单展示
- 可退出对比；Restore 行为不变
- 纯前端 diff（Vitest）；**不新增** compare HTTP API
- **Out of scope：** `server/ml/`；任意两版互比；左右双画布；OT / 掩膜 / 真 LLM

## Capabilities

### New Capabilities

- `web-annotation-revision-diff`：标注页相对当前画布的修订可视化对比（叠画 + 非几何清单）

### Modified Capabilities

- （无）`task-annotation` 的 revisions / restore 需求不变

## Impact

- **In scope：** `web/`（diff 纯函数、History UI、画布着色）；可选与前端同语义的说明性注释，无 `server/api` 路由变更
- **Out of scope：** `server/ml/`、新 HTTP compare 端点
