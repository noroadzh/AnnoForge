# web-project-nav Specification

## Purpose

Lets authenticated users browse and create projects and tasks through the web shell so they can navigate the workspace before the annotation canvas exists.

## Requirements

### Requirement: Authenticated user can list and create projects
The web application SHALL list projects accessible to the current user and SHALL allow creating a project with name and optional description via the main API.

#### Scenario: Create then see in list
- **WHEN** an authenticated user creates a project with a name
- **THEN** the new project appears in the project list

### Requirement: Authenticated user can open a project and manage tasks
The web application SHALL show project detail with its task list and SHALL allow creating a task with modality and media_key (no media upload UI in this capability).

#### Scenario: Create task on project
- **WHEN** an authenticated user opens a project and creates a task with modality and media_key
- **THEN** the task appears in that project's task list

### Requirement: Forbidden or missing project is surfaced clearly
The web application SHALL show an error state when the API denies or cannot find a project, without leaving a blank broken page.

#### Scenario: Inaccessible project
- **WHEN** an authenticated user opens a project id they cannot access
- **THEN** the application shows a clear error and does not pretend the project loaded

### Requirement: User can filter project tasks by status
The web application SHALL allow filtering the project task list by a supported task status, requesting the list API with the corresponding status query parameter, and SHALL support listing all tasks without a status filter.

#### Scenario: Filter ready
- **WHEN** the user selects status ready on the project task list
- **THEN** the application requests tasks with status=ready
- **AND** the table shows only the returned tasks

### Requirement: User can update a task status from the project list
The web application SHALL allow changing a task’s status from the project task list via the task patch API and SHALL reflect the updated status in the list.

#### Scenario: Mark submitted
- **WHEN** the user sets a task’s status to submitted in the project list
- **THEN** the application patches the task with that status
- **AND** the list shows submitted for that task

### Requirement: Admin can archive a project from settings
The web application SHALL provide an archive action on the project settings page for users who are project admins. After a successful archive, the application SHALL navigate back to the project list.

#### Scenario: Archive from settings
- **WHEN** a project admin confirms archive on project settings
- **THEN** the application calls the project update API with status archived and returns to the project list

### Requirement: Annotator can open My Tasks and project Review surfaces
The web app SHALL expose a My Tasks page for assigned work and a project Review page for submitted tasks awaiting QC.

#### Scenario: Navigate to my tasks
- **WHEN** a signed-in user opens My Tasks from navigation
- **THEN** they see tasks assigned to them with links into the annotator

#### Scenario: Admin opens review queue
- **WHEN** an admin opens a project's Review page
- **THEN** they see submitted tasks for that project with accept/reject actions

### Requirement: Project dashboard page shows progress stats
The web app SHALL expose a project dashboard page that loads and displays project stats.

#### Scenario: Open dashboard from project
- **WHEN** a user opens the project dashboard route
- **THEN** status summary figures are shown for that project
