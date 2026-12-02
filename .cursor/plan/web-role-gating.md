# web-role-gating Implementation Plan

> **OpenSpec:** `openspec/changes/web-role-gating/`

**Goal:** F-AUTH-02 — enforce viewer/annotator/admin in web UI.

## Files

- `web/src/features/auth/roles.ts` + `roles.test.ts` (new)
- `web/src/features/auth/useProjectRole.ts` (new)
- `web/src/pages/AnnotatorPage.tsx`
- `web/src/pages/ProjectDetailPage.tsx`
- `web/src/pages/ProjectSettingsPage.tsx`

## Steps

- [x] TDD: roles helpers
- [x] useProjectRole hook
- [x] Gate Annotator / Detail / Settings
- [x] `npm test && npm run build`
- [ ] tick OpenSpec tasks; archive; commit/push
