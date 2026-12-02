# Proposal: annotator-submit-task

## Why

Task statuses include `submitted`, but annotators can only change status from the project table. Submit belongs on the annotator page.

## What Changes

- AnnotatorPage: Submit button (annotator+, not lock-blocked) → `PATCH` status `submitted`
- Save dirty annotations before submit when possible
- Show current task status near actions

## Non-Goals

- Full QC accept/reject UI; new API; workflow state machine beyond existing statuses

## Capabilities

- Modified: `web-annotator-bbox` (or new thin `web-task-submit` if cleaner — use `task-workflow` + web annotator)
