# Proposal: task-prelabeled-status

## Why

SRS F-PRJ-03 expects filtering by 「预标完成」. Tasks never leave `ready` after prelabel success, so the filter cannot express that state.

## What Changes

- Add allowed task status `prelabeled`
- On successful prelabel for a task, set `task.status = prelabeled` (unless already `submitted`/`accepted`/`rejected`)
- Web `TASK_STATUSES` includes `prelabeled` for filter/edit
- Tests cover filter + worker status write

## Out of Scope

- Renaming all existing statuses to Chinese labels
- Autosave / batch prelabel UI
