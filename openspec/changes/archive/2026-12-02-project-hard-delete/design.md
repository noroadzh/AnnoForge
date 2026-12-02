# Design
Service deletes memberships, label_schema rows, prelabel_jobs, tasks (annotations via ORM cascade on task), nulls audit.project_id, deletes project. Media objects in MinIO left (orphan OK for v1).
