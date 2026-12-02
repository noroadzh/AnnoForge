## ADDED Requirements

### Requirement: User can update display name
The system SHALL allow an authenticated user to update their display_name via PATCH /auth/me.

#### Scenario: Update display name
- **WHEN** a user PATCHes display_name
- **THEN** GET /auth/me returns the new display_name

### Requirement: User can change password with current password
The system SHALL allow changing password when the current password is valid.

#### Scenario: Change password success
- **WHEN** a user posts current and new password correctly
- **THEN** subsequent login works with the new password

#### Scenario: Wrong current password
- **WHEN** current_password is wrong
- **THEN** the API returns unauthorized
