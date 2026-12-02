## ADDED Requirements

### Requirement: Annotator can rank preference responses
The preference annotator SHALL allow ranking response candidates into an ordered list persisted as `preference_rank` annotation.

#### Scenario: Rank A above B
- **WHEN** the user orders response_a before response_b and saves
- **THEN** a preference_rank item with that order is stored
