# project-workspace Specification

## Purpose
Provides project workspaces owned by authenticated users so tasks and annotations have a tenancy boundary.

## Requirements

### Requirement: Authenticated user can create a project
The system SHALL allow an authenticated user to create a project with a name and become its owner.

#### Scenario: Create project
- **WHEN** an authenticated user posts a valid project name
- **THEN** the system creates the project and returns its id and name
- **AND** associates the creator as owner/admin

### Requirement: Authenticated user can list own projects
The system SHALL list projects the current user can access (at minimum those they created).

#### Scenario: List projects
- **WHEN** an authenticated user requests the project list
- **THEN** the response includes projects they own or are a member of

### Requirement: Authenticated user can get project detail
The system SHALL return project detail for an accessible project and deny inaccessible ones.

#### Scenario: Get accessible project
- **WHEN** the owner requests project by id
- **THEN** the system returns the project

#### Scenario: Get inaccessible project denied
- **WHEN** a user requests a project they cannot access
- **THEN** the system responds with not found or forbidden

### Requirement: Admin can archive a project
The system SHALL allow a project admin to set a project's status to `archived` via an update endpoint. Status values SHALL be limited to `active` and `archived`.

#### Scenario: Archive project
- **WHEN** an admin patches a project status to archived
- **THEN** the project status becomes archived

### Requirement: Default project list excludes archived
The system SHALL exclude archived projects from the default project list for the current user. Clients MAY request archived projects via an explicit status query.

#### Scenario: Default list hides archived
- **WHEN** a member lists projects without a status filter after archiving one
- **THEN** the archived project is not included in the response

### Requirement: Admin can permanently delete a project
The system SHALL allow a project admin to permanently delete a project and its tasks/memberships via DELETE. Non-admins SHALL be forbidden.

#### Scenario: Admin deletes project
- **WHEN** an admin deletes a project
- **THEN** subsequent get returns not found
