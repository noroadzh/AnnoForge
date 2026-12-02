# Spec Delta

## ADDED Requirements

### Requirement: Admin can archive a project from settings
The web application SHALL provide an archive action on the project settings page for users who are project admins. After a successful archive, the application SHALL navigate back to the project list.

#### Scenario: Archive from settings
- **WHEN** a project admin confirms archive on project settings
- **THEN** the application calls the project update API with status archived and returns to the project list
