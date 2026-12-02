## ADDED Requirements

### Requirement: Member can export LLM preference annotations as JSON
The system SHALL provide a JSON export of preference_pair and preference_rank annotations for a project.

#### Scenario: Export includes pair choice
- **WHEN** a member downloads preferences JSON for a project with a human preference_pair
- **THEN** the response includes that pair under items with chosen value
