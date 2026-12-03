## ADDED Requirements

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
