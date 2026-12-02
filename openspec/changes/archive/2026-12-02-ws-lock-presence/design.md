# Design
`emit_project_event` from TaskLockService after commit with `{type,task_id,locked_by,locked_until,holder_email,held}`. Client on matching task_id: if held and not me → set blocked; if free → try acquire.
