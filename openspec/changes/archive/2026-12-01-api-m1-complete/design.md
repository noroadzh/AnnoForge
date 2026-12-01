# Design

## Context

Complete M1 gaps on server/api. Existing Task has media_key; no LabelSchema table; no accept-prelabel.

## Decisions

1. **LabelSchema** table: one row per project (upsert), `version` int, `definition_json` JSON.
2. **Task status** allowlist: `ready|in_progress|submitted|accepted|rejected`.
3. **accept-prelabel**: load annotations; for `status==candidate` set `source=human`, `status=draft`; bump version via relationship mutate without full wipe of non-candidates.
4. **Media**: `media_backend=local|minio` (default local under `data/media/`); MinIO used when backend=minio (optional dependency).
5. Upload endpoint multipart → create Task modality=image by default.

## Risks

- MinIO not in CI → default local; unit/integration use local.
