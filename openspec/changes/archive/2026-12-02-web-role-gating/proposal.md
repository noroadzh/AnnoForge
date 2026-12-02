# Proposal: web-role-gating

## Why

SRS F-AUTH-02 requires project role-based read/write control. The API already enforces roles; the web UI mostly ignores them (only archive is admin-gated), so viewers can attempt write actions that fail late, and annotators see admin controls.

## What Changes

- Resolve current user's membership role for a project in the web app
- Gate write UI: viewer = read-only annotate/project; annotator = annotate + upload + create task; admin = members/labels/archive/export settings writes as today
- Unit helpers for role checks

## Out of Scope

- Changing API role matrix
- SSO
- F-COL-02 locks

## Capabilities

- New: `web-role-gating`
