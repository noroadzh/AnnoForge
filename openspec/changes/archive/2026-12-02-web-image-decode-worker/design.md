# Design

## Context

Backdrop today: `resolveBackdropUrl` → blob/URL string → `CanvasController.setBackgroundImage(url)` → `FabricImage.fromURL`. No Workers under `web/`. See proposal for motivation; delta specs for requirements.

## Goals / Non-Goals

**Goals:**

- Offload decode of task-media blobs to a module Worker via `createImageBitmap`
- Keep auth fetch on main thread; transfer ArrayBuffer in / ImageBitmap out
- Fallback to existing URL path on failure
- Vite-native Worker URL pattern

**Non-Goals:**

- Downsample / dual-resolution preview
- Tile pyramids
- Moving authenticated fetch into the Worker
- Server or ML changes

## Decisions

1. **Dedicated Worker file + thin facade**  
   `web/src/workers/imageDecode.worker.ts` + `web/src/features/annotation/imageDecode.ts` (`decodeImageBitmap(blob)`). Alternatives: inline Worker string (worse DX/testability).

2. **Only task-media blob path uses Worker in this slice**  
   `http(s)` overrides keep `fromURL`. Avoids CORS/fetch duplication.

3. **Extend `setBackgroundImage` to accept `string | ImageBitmap`**  
   Bitmap branch builds `FabricImage` from the bitmap (Fabric 7 supports image sources). URL branch unchanged.

4. **AnnotatorPage orchestration**  
   After `resolveBackdropUrl`, if source was task-media (blob URL from fetched blob), prefer decoding the blob before revoke—may need `resolveBackdropUrl` / `planImageSource` to also return the `Blob` (or a parallel helper) so we do not re-fetch. Prefer returning `{ url, blob?, revoke }` from resolve path when task-media.

5. **Optional `fitToView` after load**  
   Recommended after successful background set to avoid native-megapixel viewport jank; not a substitute for the Worker requirement. Include if low-risk.

6. **Tests**  
   Unit-test message protocol helper / facade with mocked Worker; keep build green with Vite Worker import.

## Risks / Trade-offs

- [Fabric ImageBitmap API quirks] → Fallback to URL path; pin to Fabric 7 patterns in implementation.
- [Worker unsupported environments] → Catch construct/postMessage errors → fallback.
- [Double memory briefly: blob + bitmap] → Revoke object URL promptly after bitmap applied.

## Migration Plan

- Frontend-only deploy; no API change. Rollback by reverting web Worker wiring.

## Open Questions

- None for this slice (fitToView after load: default yes).
