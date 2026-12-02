# Proposal: web-annotation-autosave

## Why

SRS F-IMG-05 asks for real-time or near-real-time persistence. Saves are manual only today, so edits can be lost.

## What Changes

- Debounced autosave on AnnotatorPage when dirty and user can annotate
- Keep manual Save; skip while loading/saving/conflict/read-only
- Unit test for debounce helper

## Out of Scope

- OT/locks; offline queue
