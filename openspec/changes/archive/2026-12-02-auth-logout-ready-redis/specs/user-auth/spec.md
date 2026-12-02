## ADDED Requirements

### Requirement: Authenticated client can log out
The system SHALL expose POST `/api/v1/auth/logout` that accepts a valid JWT and returns success without requiring server-side token revocation (stateless JWT). Clients SHALL discard the local token after logout.

#### Scenario: Logout with valid token
- **WHEN** an authenticated client posts to logout
- **THEN** the response indicates success
