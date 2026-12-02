# Design

## Goals

Append-only audit on export.annotations, export.coco, project.archive.

## Decisions

1. Table `audit_events` with actor/project/action/meta_json.
2. Fire-and-forget insert in route/service after success; failures should not block primary action if possible — prefer await insert and let TX commit with request (same session).

## Open Questions

- None.
