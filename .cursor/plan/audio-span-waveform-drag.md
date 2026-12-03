# Audio span waveform drag Implementation Plan

> **OpenSpec:** [`openspec/changes/audio-span-waveform-drag/`](../../openspec/changes/audio-span-waveform-drag/)  
> **Design:** [`docs/superpowers/specs/2026-12-03-studio-depth-modalities-collab-design.md`](../../docs/superpowers/specs/2026-12-03-studio-depth-modalities-collab-design.md) §3.1

**Goal:** Drag on the audio waveform to create `audio_span` annotations.

**Architecture:** Pure time↔x helpers; canvas pointer capture for rubber-band; commit via `makeAudioSpan`.

**Tech Stack:** React + canvas + Vitest.

## Global Constraints

- No spectrogram/ASR; no server changes; readOnly disables drag

---

### Task 1: Helpers (TDD)

- [ ] Tests for `timeFromWaveX(x, width, duration)` and `normalizeDragTimes(t0, t1, minDelta)`
- [ ] Implement in `web/src/features/annotation/audioPayload.ts`

### Task 2: UI

- [ ] Pointer handlers on canvas in `AudioAnnotator.tsx`; draw drag preview; commit on pointerup
- [ ] Disable when `readOnly` or `duration <= 0`

### Verify

```bash
cd web && npm test -- audioPayload
```
