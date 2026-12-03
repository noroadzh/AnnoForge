# web-annotation-autosave 实现计划

> **OpenSpec：** `openspec/changes/web-annotation-autosave/`

**目标：** F-IMG-05 经防抖实现近实时保存。

## 文件

- `web/src/features/annotation/debounce.ts` + test
- `web/src/pages/AnnotatorPage.tsx`

## 步骤

- [x] TDD debounce
- [x] 接入 AnnotatorPage
- [x] 验证；归档；提交/推送