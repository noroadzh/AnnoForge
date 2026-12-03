## ADDED Requirements

### Requirement: Repository provides Playwright smoke for core navigation
The project SHALL provide a Playwright-based smoke test that can register/login, open projects, and reach an annotator route when `E2E_BASE_URL` points at a running stack.

#### Scenario: Smoke is documented and skippable
- **WHEN** a developer runs the documented e2e command without a live stack
- **THEN** the suite skips or no-ops without failing the default unit test script
