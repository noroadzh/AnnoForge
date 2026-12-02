# Spec Delta: web-annotator-bbox

## ADDED Requirements

### Requirement: User can draw and persist polygons
The web application SHALL let the user draw closed polygons on the annotator canvas with the current label id, and SHALL load and save them as annotations with `ann_type` polygon and a points payload in image coordinates.

#### Scenario: Draw and save polygon
- **WHEN** the user completes a polygon with at least three vertices and saves annotations
- **THEN** a subsequent load shows that polygon on the canvas

### Requirement: User can pan zoom and fit the annotator viewport
The web application SHALL provide pan and zoom controls for the annotator viewport and a fit action that scales the image into the visible area, without changing stored annotation coordinates.

#### Scenario: Zoom and pan without rewriting payloads
- **WHEN** the user zooms or pans the canvas and then saves
- **THEN** annotation payloads remain in image coordinates consistent with pre-zoom geometry
