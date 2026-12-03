# web-text-annotator 实现计划

> **OpenSpec:** `openspec/changes/web-text-annotator/`

**目标：** 最小文本分类/span 标注器（F-TXT-01）。

## 文件

- `web/src/api/tasks.ts` / taskStore — create 时带 meta
- `web/src/pages/ProjectDetailPage.tsx` — text body 字段
- `web/src/features/annotation/TextAnnotator.tsx` — 新建
- `web/src/pages/AnnotatorPage.tsx` — modality 分支
- 如有则对 text helpers 的单测

---

- [x] 实现
- [x] 勾选