## ADDED Requirements

### Requirement: Admin can permanently delete a project
The system SHALL allow a project admin to permanently delete a project and its tasks/memberships via DELETE. Non-admins SHALL be forbidden.

#### Scenario: Admin deletes project
- **WHEN** an admin deletes a project
- **THEN** subsequent get returns not found
