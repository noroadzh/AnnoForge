# web-video-annotator Specification

## Purpose

Lets annotators scrub a video task, freeze a frame, and draw geometry annotations tagged with that timestamp.

## Requirements

### Requirement: User can scrub video and annotate the current frame
The web application SHALL provide a video annotator for video-modality tasks with playback/scrubbing and geometry tools on the current frame.

#### Scenario: Annotate at time t
- **WHEN** the user seeks to a time and draws a bbox then saves
- **THEN** the annotation payload includes that time and reloads with the shape at that scrub position

### Requirement: Frame-tagged shapes are filtered by scrub time
The web application SHALL show geometry annotations whose time is near the current scrub position (and may hide others).

#### Scenario: Seek shows matching shapes
- **WHEN** the user seeks near a previously annotated time
- **THEN** shapes tagged for that time are visible on the canvas

### Requirement: Annotator can mark video time intervals
The web video annotator SHALL allow creating `video_span` annotations with start and end times (seconds) and a label id, persisted with other task annotations.

#### Scenario: Add span on current scrub range
- **WHEN** an annotator sets start/end and adds a span
- **THEN** a video_span item appears in local annotations and is included on save
