# web-prelabel-ui Spec Delta

## ADDED Requirements

### Requirement: Video annotator can start sampled prelabel
The video annotator SHALL provide a way to start prelabel with uniform sample params (interval and max frames), distinct from current-time single-frame prelabel.

#### Scenario: Sample prelabel sends interval params
- **WHEN** the user starts sample prelabel on a video task
- **THEN** the create job request includes `interval_sec` and `max_frames`
