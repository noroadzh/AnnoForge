# web-auth-ui Specification

## Purpose

Provides browser registration, login, session persistence, and logout against the existing main API auth endpoints so users can enter the product shell.

## Requirements

### Requirement: User can register and obtain a session
The web application SHALL allow a visitor to register with email, password, and display name, then establish an authenticated session using the API-issued access token.

#### Scenario: Successful register then session
- **WHEN** a visitor submits valid registration credentials
- **THEN** the application stores the access token and treats the user as authenticated

### Requirement: User can log in and stay authenticated across refresh
The web application SHALL allow login with email and password, persist the access token across page refresh, and restore the current user via the API me endpoint when possible.

#### Scenario: Refresh keeps session
- **WHEN** an authenticated user refreshes the browser
- **THEN** the application still presents them as logged in without requiring credentials again

### Requirement: Unauthenticated users cannot open protected pages
The web application SHALL redirect unauthenticated users away from protected routes to the login page, and SHALL clear the session and redirect on unauthorized API responses.

#### Scenario: Protected route without token
- **WHEN** a visitor opens the projects page without a valid session
- **THEN** the application navigates them to the login page

### Requirement: User can log out
The web application SHALL provide logout that clears the local session and prevents access to protected routes until login again.

#### Scenario: Logout clears access
- **WHEN** an authenticated user chooses logout
- **THEN** subsequent navigation to protected routes requires login
