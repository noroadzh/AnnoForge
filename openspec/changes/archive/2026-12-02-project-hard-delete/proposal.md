# Proposal: project-hard-delete
## Why
F-AUTH-03 mentions delete project; only archive exists.
## What Changes
Admin `DELETE /projects/{id}` hard-deletes project + children; audit `project.delete` (project_id cleared after record so FK allows delete); Settings Danger UI.
## Non-Goals
Soft-delete trash / restore.
