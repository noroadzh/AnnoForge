# Video timeline span edit Implementation Plan

> **OpenSpec:** [`openspec/changes/video-timeline-span-edit/`](../../openspec/changes/video-timeline-span-edit/)  
> **Design:** [`docs/superpowers/specs/2026-12-03-studio-depth-modalities-collab-design.md`](../../docs/superpowers/specs/2026-12-03-studio-depth-modalities-collab-design.md) §3.2

**Goal:** Timeline view/edit for `video_span` + arrow-key frame step.

**Architecture:** Pure time helpers; `VideoTimeline` component; AnnotatorPage integration.

**Tech Stack:** React + Vitest.

## Tasks

- [ ] Helpers + tests (`FRAME_STEP_SEC`, `timeFromTimelineX`, `nudgeTime`, `moveSpan`, `resizeSpanEdge`)
- [ ] `VideoTimeline.tsx` + AnnotatorPage mount
- [ ] ArrowLeft/Right seek
- [ ] Verify `npm test`
