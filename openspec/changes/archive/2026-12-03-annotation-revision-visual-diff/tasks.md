# Tasks

## 1. Diff 纯函数（TDD）

- [x] 1.1 新增 `web/src/features/annotation/annotationDiff.test.ts`：覆盖 bbox 增/删/改/未变、polygon 容差、非几何清单分类；先红后绿。验证：`cd web && npm test -- --run src/features/annotation/annotationDiff.test.ts`
- [x] 1.2 实现 `web/src/features/annotation/annotationDiff.ts`（`GEOM_EPS=1e-3`，`diffAnnotations`）与 `fromRevisionItem`（可放同文件或 `ShapeSerializer` 旁）。验证：上条测试全绿

## 2. 画布叠画与 History UI

- [x] 2.1 扩展画布样式/加载路径：按 diff 状态着色（绿/红/琥珀），diff 模式只读或禁用编辑污染。验证：手工或最小单测断言 style 映射
- [x] 2.2 `AnnotatorPage` History：行「对比」、图例、非几何清单、「退出对比」；不破坏 Restore。验证：`cd web && npm test -- --run` 相关用例 + 手动点通路径

## 3. 收尾

- [x] 3.1 更新 backlog 将该项标为进行中/完成意向；必要时一句 README/web README。验证：文案与行为一致
- [x] 3.2 全量 `cd web && npm test -- --run` 通过

## Workflow follow-up

- OpenSpec archive + sync specs（实现验收后）
- 提交 / 推送（用户明确要求时）
