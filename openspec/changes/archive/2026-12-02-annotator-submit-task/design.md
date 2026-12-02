# Design: annotator-submit-task

Reuse `updateTaskStatus`. On Submit: if dirty, await save; on success PATCH `submitted` and update local `task.status`. Disable when readOnly/saving/already submitted|accepted. No new backend.
