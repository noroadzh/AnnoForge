# prelabel-jobs Spec Delta

## ADDED Requirements

### Requirement: Video prelabel supports uniform time sampling
When `params.times` is absent, the system SHALL accept `params.interval_sec` (and optional `t_start`, `t_end`, `max_frames`) to generate a list of sample times for video tasks, extract frames at those times, and stamp geometry candidates with `payload.t`. Explicit `params.times` SHALL take precedence over sampling.

#### Scenario: Sample by interval
- **WHEN** a video prelabel job runs with `interval_sec` and `max_frames` and without `times`
- **THEN** the system runs inference for up to `max_frames` frames spaced by `interval_sec` from `t_start`

#### Scenario: Explicit times win
- **WHEN** both `times` and `interval_sec` are provided
- **THEN** the system uses `times` and does not expand from `interval_sec`
