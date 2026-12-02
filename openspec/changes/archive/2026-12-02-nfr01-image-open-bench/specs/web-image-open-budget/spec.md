## ADDED Requirements

### Requirement: Image decode path has an enforceable open budget
The web client SHALL define a 3000ms budget for image blob decode to bitmap and provide a measurable helper used by automated tests.

#### Scenario: Decode completes within budget in unit bench
- **WHEN** a synthetic image blob is decoded via the measured helper under test
- **THEN** elapsed time is below 3000ms
