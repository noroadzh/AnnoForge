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
