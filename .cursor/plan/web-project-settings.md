# web-project-settings Implementation Plan

> **OpenSpec change:** `openspec/changes/web-project-settings/`  
> **For agentic workers:** REQUIRED SUB-SKILL: subagent-driven-development or executing-plans.

**Goal:** Project settings UI for members, label schema, and annotation JSON export.

**Architecture:** New settings page with Ant Tabs; thin API modules; page-local state; download via blob.

**Tech Stack:** Existing React/Ant/Vite stack.

## Global Constraints

- `web/` only; consume existing APIs
- Labels editor: list of `{id,name}` under `definition.labels`
- Verify: `cd web && npm test && npm run build`

## File map

| Path | Role |
|------|------|
| `web/src/api/members.ts` | list/add/patch/delete |
| `web/src/api/labelSchema.ts` | get/put |
| `web/src/api/export.ts` | fetch export JSON |
| `web/src/pages/ProjectSettingsPage.tsx` | tabs UI |
| `web/src/App.tsx` | route |
| `web/src/pages/ProjectDetailPage.tsx` | Settings link |

---

### Task 1: API helpers + tests

- [x] members/labelSchema/export modules
- [x] helper test: `buildLabelDefinition` / `exportFilename`

### Task 2: Settings page

- [x] Members / Labels / Export tabs
- [x] Route `/projects/:projectId/settings`

### Task 3: Docs + OpenSpec checkboxes

- [x] `web/README.md` routes; OpenSpec tasks ticked; `npm test` + `npm run build` pass

## Spec coverage

| Capability | Tasks |
|------------|-------|
| `web-project-members` | 1–2 |
| `web-label-schema-ui` | 1–2 |
| `web-export-ui` | 1–2 |
