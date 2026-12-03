# web-audio-annotator Specification

## Purpose

Let annotators play audio tasks, view a simple waveform, and label time ranges.

## Requirements

### Requirement: User can label audio segments on a waveform timeline
The web app SHALL provide an audio annotator for audio modality tasks with playback, a simple waveform, and the ability to persist start/end segment annotations via the annotations API.

#### Scenario: Add audio segment
- **WHEN** a user sets start and end times, adds a segment, and saves
- **THEN** the annotation set includes an `audio_span` with those times

### Requirement: User can create an audio span by dragging on the waveform
The audio annotator SHALL allow creating an `audio_span` by dragging across the waveform canvas, mapping horizontal position to time using the media duration, when not read-only.

#### Scenario: Drag creates audio_span
- **WHEN** the user presses, drags a non-trivial horizontal range on the waveform, and releases while not read-only and duration is known
- **THEN** the annotation list gains an `audio_span` whose start/end match the dragged time range (ordered)

#### Scenario: Read-only blocks waveform drag span
- **WHEN** the annotator is read-only
- **THEN** dragging on the waveform SHALL NOT add an audio span
