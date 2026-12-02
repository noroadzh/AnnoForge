# Proposal: web-batch-prelabel

## Why

SRS F-ML-01 allows prelabel on a task or batch. API already accepts `task_ids[]`; the web only starts jobs for the open annotator task.

## What Changes

- `prelabelStore.start` accepts one or many task ids
- Project detail: select tasks + Run prelabel for selection (annotator+)
- Tests for multi-id start

## Out of Scope

- Per-row progress table; WS project-list refresh (later F-COL-01)
