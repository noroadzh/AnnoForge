# Proposal: ws-lock-presence
## Why
M3/F-COL-02 soft lock exists but peers do not learn lock release via WS; presence of holder is only via 409 text.
## What Changes
Emit `task.lock` on acquire/release; Annotator listens and refreshes lock / retries acquire; show holder_email in UI.
## Non-Goals
Cursor sharing / OT.
