# annotator-submit-task 实现计划

> **OpenSpec:** `openspec/changes/annotator-submit-task/`

**目标：** AnnotatorPage 上的 Submit 按钮 → 状态 `submitted`。

## 文件

- `web/src/pages/AnnotatorPage.tsx`
- `web/src/api/tasks.ts` (existing)

## 步骤

- [x] 接入 Submit（先 save-if-dirty 再 PATCH）
- [x] Archive + commit