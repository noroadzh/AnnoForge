# Proposal: annotation-revision-restore

## Why
Revision history lists snapshots but QC cannot restore a prior version.

## What Changes
`POST /tasks/{id}/annotation-revisions/{revision_id}/restore` using current optimistic version; History UI Restore button; creates a new revision after restore.

## Non-Goals
Side-by-side visual diff canvas.
