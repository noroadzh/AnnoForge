# Proposal: e2e-smoke-playwright

## Why
Optional O2: need a documented browser smoke path (login → projects → open annotator) beyond unit tests.

## What Changes
- Playwright smoke under `web/e2e/`
- npm script `test:e2e`; skips unless `E2E_BASE_URL` set
- Docs in test plan / optional design

## Capabilities
### New: `web-e2e-smoke`
### Impact: `web/` only; no server behavior change
