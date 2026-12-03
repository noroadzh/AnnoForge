# prelabel-jobs Spec Delta

## ADDED Requirements

### Requirement: Video prelabel can use params.times for frame seek
When creating or running a prelabel job for a video task, the system SHALL accept optional `params.times` (list of seconds). For each time, it SHALL extract a frame near that time (via ffmpeg or equivalent) for vision inference. When `times` is absent or empty, the system SHALL keep poster/first-frame behavior.

#### Scenario: Seek frame at given time
- **WHEN** a video task prelabel runs with `params.times` containing a positive time T
- **THEN** the infer input is built from a frame extracted near T (not only t=0)

#### Scenario: Default without times
- **WHEN** a video task prelabel runs without `params.times`
- **THEN** behavior remains poster/first-frame extraction

### Requirement: Video prelabel candidates carry payload.t
For video tasks, geometry candidates produced from a timed frame SHALL include `payload.t` (seconds) so clients can filter by playback time.

#### Scenario: Stamp t on geometry candidates
- **WHEN** vision prelabel completes for a video task using time T
- **THEN** persisted geometry candidate payloads include `t` equal to T (within documented precision)
