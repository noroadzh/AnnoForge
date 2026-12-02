# Proposal: prelabel-fail-ws

## Why

F-COL-01 / F-ML-02: clients only get `prelabel.done` on success; failures leave UIs polling or silent.

## What Changes

- Broadcast `prelabel.done` with `status=failed` (+ error snippet) when the worker marks a job failed
- API test asserting hub receives failed event (mock hub or capture)

## Out of Scope

- `prelabel.progress` streaming; ProjectDetail WS subscribe
