# web-project-members Specification

## Purpose

Lets project admins manage membership and roles from the web UI using the existing members API.

## Requirements

### Requirement: Admin can list and add members by email
The web application SHALL show project members and SHALL allow an admin to add an existing user by email with a role.

#### Scenario: Add member
- **WHEN** an admin submits a registered user email and role on the project settings members tab
- **THEN** the member appears in the members list

### Requirement: Admin can change role or remove a member
The web application SHALL allow an admin to update a member role and remove another member (not themselves) via the members API.

#### Scenario: Remove member
- **WHEN** an admin removes another member
- **THEN** that user no longer appears in the members list
