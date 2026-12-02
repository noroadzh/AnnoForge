# user-auth Specification

## Purpose
Lets users register and log in to the main API with JWT so subsequent project and annotation APIs can identify the caller.

## Requirements

### Requirement: User can register with email and password
The system SHALL allow a new user to register with a unique email and password and persist a password hash (never plaintext).

#### Scenario: Successful registration
- **WHEN** a client submits a valid unused email and password to the register endpoint
- **THEN** the system creates the user and returns a representation that includes the user id and email
- **AND** does not return the password or password hash

#### Scenario: Duplicate email rejected
- **WHEN** a client registers with an email that already exists
- **THEN** the system responds with a client error indicating conflict or validation failure

### Requirement: User can log in and receive a JWT
The system SHALL authenticate email/password and return a bearer JWT usable for protected routes.

#### Scenario: Successful login
- **WHEN** a client submits correct credentials to the login endpoint
- **THEN** the response includes an access token

#### Scenario: Invalid credentials rejected
- **WHEN** a client submits wrong password
- **THEN** the system responds with an unauthorized or equivalent client error

### Requirement: Current user endpoint requires authentication
The system SHALL expose a current-user endpoint that returns the authenticated user when a valid JWT is provided.

#### Scenario: Me with valid token
- **WHEN** a client calls the me endpoint with a valid bearer token
- **THEN** the response includes that user's id and email

#### Scenario: Me without token rejected
- **WHEN** a client calls the me endpoint without a valid token
- **THEN** the system responds with unauthorized

### Requirement: Authenticated client can log out
The system SHALL expose POST `/api/v1/auth/logout` that accepts a valid JWT and returns success without requiring server-side token revocation (stateless JWT). Clients SHALL discard the local token after logout.

#### Scenario: Logout with valid token
- **WHEN** an authenticated client posts to logout
- **THEN** the response indicates success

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
