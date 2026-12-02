## ADDED Requirements

### Requirement: Annotator can open My Tasks and project Review surfaces
The web app SHALL expose a My Tasks page for assigned work and a project Review page for submitted tasks awaiting QC.

#### Scenario: Navigate to my tasks
- **WHEN** a signed-in user opens My Tasks from navigation
- **THEN** they see tasks assigned to them with links into the annotator

#### Scenario: Admin opens review queue
- **WHEN** an admin opens a project's Review page
- **THEN** they see submitted tasks for that project with accept/reject actions
