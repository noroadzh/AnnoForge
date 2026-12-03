# web-realtime-ui Spec Delta

## ADDED Requirements

### Requirement: UI shows project online presence
Project-scoped pages that already subscribe to the project WebSocket SHALL display the current online user emails from `presence.update` events.

#### Scenario: Annotator shows online list
- **WHEN** the annotator receives `presence.update` for the open project
- **THEN** the UI shows the listed user emails (or an empty online hint)
