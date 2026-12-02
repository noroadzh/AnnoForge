# web-audio-annotator Specification

## Purpose

Lets annotators play audio tasks, view a simple waveform, and label time spans.

## Requirements

### Requirement: User can annotate audio spans on a waveform timeline
The web application SHALL provide an audio annotator for audio-modality tasks with playback, a simple waveform, and the ability to add start/end span annotations persisted via the annotations API.

#### Scenario: Add audio span
- **WHEN** the user sets start and end times and adds a span then saves
- **THEN** the annotation set includes an audio_span with those times
