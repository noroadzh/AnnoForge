# Proposal: annotation-revision-history

## Why
SRS stakeholders call out annotation history for QC; only live annotations + version exist today.

## What Changes
Persist a revision snapshot on each successful annotation PUT; `GET /tasks/{id}/annotation-revisions`; minimal History UI on annotator.

## Non-Goals
Full OT replay, diff UI, unlimited retention policy engine.
