# 设计：标注修订可视化 diff（叠画）

- 日期：2026-12-03
- 状态：待实现（brainstorm 已确认）
- 关联 backlog：修订可视化 diff

## 目标

在图像标注页 History 中选择某一修订，相对**当前画布标注**做可视化对比：

- **叠画**：`bbox` / `polygon` / `segmentation` — 绿=仅修订有、红=仅当前有、琥珀=同 id 几何变更
- **清单**：其它 `ann_type` 以增/删/改列表展示（不强制叠画）
- 可退出对比；既有 **Restore** 行为不变

## 非目标

- 任意两版修订互比 / 修订 vs 上一版（可后续扩展）
- 左右双画布
- OT、像素掩膜、真 LLM
- 本轮新增 compare HTTP API（列表已含完整 `items_json`）

## 对比基准

**选中修订 `items_json` vs 当前 `useAnnotationStore`（或等价内存态）**。

## 方案

采用 **前端 diff（方案 A）**：

1. 复用 `GET …/annotation-revisions` 返回的快照（字段为 `payload`，非 `payload_json`）
2. 客户端按标注 `id` 对齐做 diff
3. 画布进入只读叠画模式（或临时样式层），不写回保存路径直至退出

若日后列表过大，再抽 `compare` API；不在本变更范围。

## 前端

| 部件 | 说明 |
|------|------|
| `annotationDiff.ts` | 纯函数：`diffAnnotations(revisionItems, currentItems)` → `{ added, removed, changed, unchanged }`；几何用容差比较 bbox / points |
| `fromRevisionItem` | 修订快照 → 与 `fromApiItem` 兼容的内存项（`payload` → 内部形状） |
| History UI | 行操作「对比」；进入 diff 模式；「退出对比」恢复当前编辑态与默认样式 |
| 画布 | 复用 `CanvasController` / `styleFor`（或等价）按 diff 状态着色；diff 期间禁用会污染当前草稿的编辑（或明确只读） |

颜色约定：绿 added（在修订、不在当前）、红 removed（在当前、不在修订）、琥珀 changed。语义以「相对当前，修订如何不同」为准，并在 UI 用简短图例说明。

## 后端

本轮**不新增路由**。契约仍为既有 revisions 列表 / restore。

可选（非必须）：无独立 diff 服务模块；以 Web 单测为验收主力。若实现阶段需要「后端也有交付物」，可增加与前端同语义的纯函数单测镜像，仍不暴露 HTTP。

## 数据对齐规则

1. 主键：标注 `id`（UUID 字符串）
2. 几何类型：`bbox`、`polygon`、`segmentation`（segmentation 按 polygon `points`）
3. 几何相等：绝对像素容差常量 `GEOM_EPS = 1e-3`（bbox 各字段与 polygon 各点坐标）
4. 非几何：`id` 存在性 + `ann_type` / `label_id` / payload 规范化 JSON 比较 → 清单行

## 错误与边界

- 无修订 / 空 `items_json`：提示无可对比内容
- 当前无标注、修订有：全部为「仅修订有」（绿）
- 非图像任务页：本能力挂在图像 Annotator；其它模态可不入口或仅清单（实现时与现有 History 入口一致——仅已有 History 的页）

## 测试

- Vitest：`annotationDiff` — bbox 增、删、改、未变；polygon 点序/容差；非几何清单分类
- 手动 / 组件级（可选）：History「对比」→ 叠色 →「退出」后可继续编辑；Restore 仍可用

## 验收

1. History 选修订点「对比」，画布叠色与图例一致  
2. 非几何变更出现在清单  
3. 「退出对比」后恢复当前编辑态，未误保存 diff 样式  
4. Restore 流程不被破坏  
5. 相关单元测试通过  

## 实现顺序（预告）

1. OpenSpec propose（web 规格 delta + tasks）  
2. `.cursor/plan/annotation-revision-visual-diff.md`  
3. TDD：先 `annotationDiff` 测试再 UI 接线  
