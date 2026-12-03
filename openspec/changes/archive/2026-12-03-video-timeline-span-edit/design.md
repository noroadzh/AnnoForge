# Design: video-timeline-span-edit

## Context

Parent design §3.2. AnnotatorPage already lists video spans and scrub slider.

## Decisions

1. Helpers in `videoSpan.ts`: `FRAME_STEP_SEC = 1/30`, `timeFromTimelineX`, `nudgeTime`, `moveSpan`, `resizeSpanEdge` (clamp to `[0, duration]`, enforce `t_end > t_start`).
2. New `VideoTimeline.tsx`: canvas/div track; playhead; span blocks; pointer modes move / resize-start / resize-end (edge hit ~6px).
3. AnnotatorPage: mount timeline under slider; window keydown ArrowLeft/Right when video task focused (skip if typing in input); update video.currentTime.
4. readOnly: no drag edits; seek + step still ok (view).

## Non-Goals

Multi-lane tracks, keyframe editor, server changes.
