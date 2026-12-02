# Spec Delta: task-workflow

## ADDED Requirements

### Requirement: Annotator can submit a task from the annotator page
The web annotator SHALL allow an annotator who can edit the task to mark the task status as `submitted` without leaving the page, using the existing task status update API.

#### Scenario: Submit from annotator toolbar
- **WHEN** an annotator clicks Submit on an unlocked editable task
- **THEN** the task status becomes submitted via the task status API
