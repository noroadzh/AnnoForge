# Proposal: task-review-accept-reject

## Why

F-PRJ-03 lists accepted/rejected as filterable workflow states, but only Submit exists; admins cannot complete review from the project task table.

## What Changes

- API: `accepted` / `rejected` require project **admin**; other statuses stay annotator+
- Emit `task.updated` on status PATCH (also closes F-COL-01 gap for status)
- Project detail: admin Accept/Reject on submitted (+ batch); status Select options by role

## Non-Goals

- Separate review comments, QC assignment queue, OT
