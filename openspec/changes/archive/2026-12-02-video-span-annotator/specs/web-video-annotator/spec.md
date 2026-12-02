## ADDED Requirements

### Requirement: Annotator can mark video time intervals
The web video annotator SHALL allow creating `video_span` annotations with start and end times (seconds) and a label id, persisted with other task annotations.

#### Scenario: Add span on current scrub range
- **WHEN** an annotator sets start/end and adds a span
- **THEN** a video_span item appears in local annotations and is included on save
