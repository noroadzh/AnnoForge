# project-members Specification

## Purpose

Allows project admins to manage members with roles and enforces role-based write access for annotation workflows.

## Requirements

### Requirement: Admin can add a member by email with a role
The system SHALL allow a project admin to add an existing user by email with role admin, annotator, or viewer.

#### Scenario: Add annotator
- **WHEN** an admin posts a member email with role annotator for an accessible project
- **THEN** the membership is listed for that project

### Requirement: Viewer cannot mutate annotations
The system SHALL reject annotation write attempts from viewers with forbidden.

#### Scenario: Viewer put annotations denied
- **WHEN** a viewer puts annotations on a task in the project
- **THEN** the system responds with forbidden
