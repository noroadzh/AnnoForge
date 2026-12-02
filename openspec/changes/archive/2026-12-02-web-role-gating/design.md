# Design: web-role-gating

## Approach

Reuse `listMembers` + `authStore.me` to derive `myRole` for the current project. Pure helpers:

- `roleAtLeast(role, minimum)` mirroring `server/api/app/core/roles.py`
- `canAnnotate` = annotator+; `canAdmin` = admin

Load members once on ProjectDetail / Annotator / Settings (or a tiny `useProjectRole(projectId)` hook). Disable or hide write controls when insufficient.

## UI matrix

| Action | viewer | annotator | admin |
|--------|--------|-----------|-------|
| View tasks / open annotator / export download | ✓ | ✓ | ✓ |
| Create task / upload / save annotations / prelabel / status change | | ✓ | ✓ |
| Members CRUD / labels PUT / archive | | | ✓ |

## Alternatives

- Decode role from JWT claims — rejected; membership is per-project and already listed via API.
