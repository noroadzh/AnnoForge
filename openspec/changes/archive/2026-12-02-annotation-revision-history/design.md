# Design
`annotation_revisions` table: task_id, project_id, version, actor_id, items_json, created_at. Written after replace_annotations. List newest first, limit capped at 50.
