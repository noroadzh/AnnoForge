# web-prelabel-ui Spec Delta

## ADDED Requirements

### Requirement: Video annotator passes current playback time into prelabel
On the video annotator, when the user starts prelabel for the open task, the client SHALL include `params.times` with the current player time in seconds.

#### Scenario: Run prelabel at scrub position
- **WHEN** the user runs prelabel on a video task with the player at time T
- **THEN** the create-prelabel request includes `params.times` containing T

#### Scenario: Image prelabel unchanged
- **WHEN** the user runs prelabel on an image task
- **THEN** the client need not send video `times` (empty params or omit times)
