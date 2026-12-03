# web-video-annotator Specification

## Purpose

Allow annotators to scrub video tasks, freeze frames, and draw geometry stamped with the current timestamp, plus interval `video_span` labels.

## Requirements

### Requirement: User can scrub video and annotate the current frame
The web app SHALL provide a video annotator for video modality tasks with playback/scrubbing and geometry tools on the current frame.

#### Scenario: Annotate at time t
- **WHEN** the user seeks to a time, draws a bbox, and saves
- **THEN** the annotation payload includes that time and reloads with the shape at that scrub position

### Requirement: Filter frame-tagged shapes by scrub time
The web app SHALL show geometry annotations whose time is near the current scrub position (and may hide others).

#### Scenario: Shapes appear after seek
- **WHEN** the user seeks near a previously annotated time
- **THEN** shapes tagged for that time are visible on the canvas

### Requirement: Annotator can mark video time intervals
The video annotator SHALL allow creating `video_span` annotations with start/end times (seconds) and a label id, persisted with other task annotations.

#### Scenario: Add span for current scrub range
- **WHEN** the annotator sets start/end and adds a span
- **THEN** a `video_span` item appears in local annotations and is included on save

### Requirement: User can edit video spans on a timeline
The video annotator SHALL show a timeline of `video_span` annotations and allow dragging a span or its endpoints to update `t_start`/`t_end` when not read-only.

#### Scenario: Drag moves or resizes span
- **WHEN** the user drags a span body or endpoint on the timeline while not read-only
- **THEN** that span's times update accordingly and remain ordered within `[0, duration]`

### Requirement: User can step video time with arrow keys
The video annotator SHALL advance or rewind the current playback time by a fixed frame step (1/30s) when ArrowRight or ArrowLeft is pressed in the video annotator context (and not while typing in a text field).

#### Scenario: Arrow keys nudge current time
- **WHEN** the user presses ArrowRight or ArrowLeft while annotating a video task and focus is not in a text input
- **THEN** the current time moves by one frame step and the video element seeks to that time
