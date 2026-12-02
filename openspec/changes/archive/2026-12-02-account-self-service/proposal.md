# Proposal: account-self-service
## Why
Users cannot change display name or password after register.
## What Changes
PATCH /auth/me, POST /auth/me/password, /account page + nav.
## Non-Goals
SSO, email verification, password reset email.
