# Proposal: audio-span-waveform-drag

## Why

Audio annotator MVP only uses numeric times / mark-at-playhead. Studio-depth slice 2 needs drag-select on the waveform to create `audio_span`s.

## What Changes

- Pointer drag on waveform canvas → `[t0, t1)` seconds → `makeAudioSpan`
- Visual rubber-band while dragging; keep numeric inputs and Mark start/end
- `readOnly` disables drag

## Capabilities

### New Capabilities

- （无）

### Modified Capabilities

- `web-audio-annotator`: waveform drag-to-span

## Impact

- **In scope:** `web/` (`AudioAnnotator`, `audioPayload` helpers/tests)
- **Out of scope:** spectrogram, ASR, `server/` schema, video/collab slices
