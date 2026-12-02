## ADDED Requirements

### Requirement: Model list reports stub or real mode
The ML models list SHALL include a `mode` field of `stub` or `real` for adapters that support it so clients can display whether weights are active.

#### Scenario: Listed models include mode
- **WHEN** a client fetches the models list
- **THEN** YOLO/SAM/LLM entries include a mode string
