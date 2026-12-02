# Tasks

## 1. Role helpers + hook

- [x] 1.1 `web/src/features/auth/roles.ts` + unit tests (`roleAtLeast`, canAnnotate/canAdmin)
- [x] 1.2 `useProjectRole(projectId)` load members + derive myRole

## 2. Gate pages

- [x] 2.1 AnnotatorPage: readonly when !canAnnotate
- [x] 2.2 ProjectDetailPage: hide/disable create/upload/status when !canAnnotate
- [x] 2.3 ProjectSettingsPage: admin-only members/labels/archive; keep export for viewer+

## 3. Verify

- [x] 3.1 `npm test` + `npm run build`
