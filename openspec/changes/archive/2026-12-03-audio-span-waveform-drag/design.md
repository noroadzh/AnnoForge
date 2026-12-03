# Design: audio-span-waveform-drag

## Context

Parent: `docs/superpowers/specs/2026-12-03-studio-depth-modalities-collab-design.md` §3.1.  
`AudioAnnotator` already draws peaks, playhead, and existing span overlays.

## Decisions

1. Pure helper `timeFromWaveX(x, width, duration)` and `normalizeDragTimes(a, b)` for TDD.
2. On pointerdown (if not readOnly): capture pointer, record `dragStartX`; on move update preview; on up if `|t1-t0| > eps` call `onChange` with `makeAudioSpan`.
3. Click without meaningful drag does not add a span (eps ~ 0.02s or 2px).
4. Existing Mark start/end + inputs remain.

## Non-Goals

Spectrogram, zoom, ASR, server changes.
