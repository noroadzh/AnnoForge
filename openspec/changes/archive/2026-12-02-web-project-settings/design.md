# Design

## Context

See `proposal.md` — Why. APIs: members CRUD, GET/PUT label-schema, GET export/annotations. Project detail page already exists.

## Goals / Non-Goals

**Goals:**
- Settings route with Members / Labels / Export tabs
- Simple labels table editor (id + name) mapped to `{ labels: [...] }`
- Export download via blob

**Non-Goals:**
- Rich taxonomy tree UI; COCO converter; inviting unregistered users; polygon

## Decisions

1. **Route** `/projects/:projectId/settings` + link “Settings” on project detail.
2. **Tabs** Ant Design Tabs: Members | Labels | Export.
3. **Members:** table + modal add (email, role select); patch role Select; delete Popconfirm.
4. **Labels:** editable table of `{id,name}`; save PUT `{ definition: { labels } }`; preserve unknown definition keys when possible by merge on save.
5. **Export:** button → GET export → `Blob` + `<a download="project-{id}-annotations.json">`.
6. **Stores/API:** `web/src/api/members.ts`, `labelSchema.ts`, `export.ts`; light local state or small stores — prefer page-level state + API modules (YAGNI).

## Risks / Trade-offs

- [Viewer opens settings] → read where allowed; writes show API 403 message  
- [JSON-only labels editor] → enough for M1; richer UI later

## Migration Plan

- Frontend-only

## Open Questions

- None
