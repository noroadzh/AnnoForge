# Proposal: task-soft-lock

## Why

F-COL-02 needs a conflict strategy beyond optimistic annotation versions. Minimal exclusive soft lock per task (TTL), not OT.

## What Changes

- Task columns `locked_by` / `locked_until`
- API: acquire / heartbeat / release / get lock
- AnnotatorPage acquires lock on open, heartbeats, releases on leave; shows holder if busy

## Out of Scope

- OT; presence cursors; multi-resource locks
