# Proposal: web-audio-annotator

## Why

SRS F-AUD-01: audio clip annotation with waveform. Minimal slice: player, time scrub, simple waveform peaks, audio_span annotations.

## What Changes

- Audio modality branch on AnnotatorPage
- `AudioAnnotator`: player + canvas waveform + add span (start/end)
- Upload modality detection for audio/*
- Helpers/tests for audio_span payload

## Out of Scope

- Multi-track editing; spectrogram; ML audio models
