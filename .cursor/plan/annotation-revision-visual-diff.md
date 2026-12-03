# annotation-revision-visual-diff 实现计划

> **OpenSpec：** `openspec/changes/annotation-revision-visual-diff/`  
> **设计：** `docs/superpowers/specs/2026-12-03-annotation-revision-visual-diff-design.md`  
> **面向 Agent 执行者：** 必选子技能：subagent-driven-development 或 executing-plans；按 TDD 勾选推进。

**目标：** History 选修订相对当前画布叠画 diff（几何着色 + 非几何清单），可退出；Restore 不变；无新 HTTP API。

**架构：** 前端纯函数 `diffAnnotations` + AnnotatorPage 对比模式；复用 revisions 列表的 `items_json`（`payload`）。

**技术栈：** React / TypeScript / Fabric / Zustand / Vitest；OpenSpec web-annotation-revision-diff。

## 全局约束

- 不改 `server/api` 路由；不碰 `server/ml`
- `GEOM_EPS = 1e-3`；绿=仅修订、红=仅当前、琥珀=几何变更
- 对比模式不得误保存 diff 样式

## 文件

| 路径 | 职责 |
|------|------|
| `web/src/features/annotation/annotationDiff.ts` | diff + fromRevisionItem |
| `web/src/features/annotation/annotationDiff.test.ts` | Vitest |
| `web/src/features/annotation/CanvasController.ts` / style 辅助 | 叠色 |
| `web/src/pages/AnnotatorPage.tsx` | History 对比 / 退出 / 清单 |
| `.cursor/plan/srs-gap-priority-backlog.md` | 状态 |

## 步骤

### Task 1 — diff 纯函数

- [x] 1.1 写失败测试（bbox 增删改未变、polygon、非几何）
- [x] 1.2 跑测确认失败：`cd web && npm test -- --run src/features/annotation/annotationDiff.test.ts`
- [x] 1.3 实现 `annotationDiff.ts` 使测试通过

### Task 2 — UI

- [x] 2.1 画布按 diff 状态着色 + 只读模式
- [x] 2.2 History「对比」/ 图例 / 非几何清单 /「退出对比」
- [x] 2.3 确认 Restore 仍可用

### Task 3 — 验证

- [x] 3.1 `cd web && npm test -- --run`
- [x] 3.2 勾选 OpenSpec `tasks.md`；更新 backlog

## 参考

- `web/src/api/annotationRevisions.ts`
- `web/src/features/annotation/ShapeSerializer.ts`（`fromApiItem` / payload 守卫）
