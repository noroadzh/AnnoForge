## ADDED Requirements

### Requirement: OIDC authorization code with PKCE issues local JWT
When OIDC is configured, the system SHALL redirect through a standards-based authorization-code + PKCE flow, redeem the code at the token endpoint, resolve a verified email, JIT-provision or match a local user, and redirect to the web app with a local JWT. Unconfigured OIDC SHALL return 501.

#### Scenario: Unconfigured OIDC returns 501
- **WHEN** `ANNOFORGE_OIDC_ISSUER` or client id is empty
- **THEN** `GET /api/v1/auth/oidc/login` returns 501

#### Scenario: Callback provisions user from IdP email
- **WHEN** a valid callback completes token exchange yielding email `a@example.com`
- **THEN** a local user with that email exists (or is reused) and the redirect includes `oidc_token`

### Requirement: Inactive users cannot login
Local password login SHALL reject users with `is_active=false`.

#### Scenario: Disabled user login fails
- **WHEN** a user with `is_active=false` posts valid credentials to `/auth/login`
- **THEN** the API returns 401
