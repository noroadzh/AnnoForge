# Proposal: project-annotation-types
## Why
F-PRJ-01 requires configuring annotation types per project; only labels exist today.
## What Changes
Label schema `definition.annotation_types: string[]`; Settings editor; create-task modality filtered/hinted by configured types when set.
## Non-Goals
Enforcing ann_type on every save server-side (hint UI first).
