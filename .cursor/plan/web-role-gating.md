# web-role-gating 实现计划

> **OpenSpec:** `openspec/changes/web-role-gating/`

**目标：** F-AUTH-02 — 在 Web UI 强制执行 viewer/annotator/admin。

## 文件

- `web/src/features/auth/roles.ts` + `roles.test.ts`（新建）
- `web/src/features/auth/useProjectRole.ts`（新建）
- `web/src/pages/AnnotatorPage.tsx`
- `web/src/pages/ProjectDetailPage.tsx`
- `web/src/pages/ProjectSettingsPage.tsx`

## 步骤

- [x] TDD：roles helpers
- [x] useProjectRole hook
- [x] 门禁 Annotator / Detail / Settings
- [x] `npm test && npm run build`
- [ ] 勾选 OpenSpec tasks；archive；commit/push