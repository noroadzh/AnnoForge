# Proposal: web-annotator-polygon-panzoom

## Why

M1 requires image bbox **and** polygon, plus pan/zoom (F-IMG-01/03). The annotator today is bbox-only with a fixed canvas size and no viewport controls.

## What Changes

- Tools: `bbox | polygon | select | pan`
- Polygon draw (click points, close via double-click/Enter; Esc cancels); persist `{ points: [[x,y],…] }`
- Wheel zoom (pointer-centered), pan drag, Fit-to-view
- Serializer/load/save round-trip for bbox + polygon; candidate styling for polygons

## Capabilities

- `web-annotator-bbox` (MODIFIED): polygon tool + viewport pan/zoom/fit on the same annotator

## Out of Scope

- Mask / SAM
- Server-side payload schema enforcement
- Web Workers / tiled large images
- Video modalities

## Success Criteria

1. Draw/save/reload a polygon with ≥3 points
2. Bbox behavior unchanged
3. Pan, zoom, Fit work without mutating stored coordinates
4. `cd web && npm test && npm run build` pass
