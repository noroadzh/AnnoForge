# Design

`TaskService.update_status`: if status in `{accepted,rejected}` → `require_role(admin)` else `annotator`. After commit → `emit_project_event(task.updated, task_id, status)`.

Web: `canAdmin` from `useProjectRole`; Review column with Accept/Reject when `status===submitted` && admin; selected-row batch Accept/Reject; Select options = all statuses for admin, else exclude accepted/rejected unless already current.
