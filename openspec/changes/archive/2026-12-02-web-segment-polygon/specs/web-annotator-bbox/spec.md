# Spec Delta: web-annotator-bbox

## ADDED Requirements

### Requirement: User can draw segmentation polygons
The web application SHALL provide a segmentation tool that draws closed polygons and persists them as annotations with `ann_type` segmentation and a points payload in image coordinates (polygon approximation; not pixel masks).

#### Scenario: Draw and save segmentation
- **WHEN** the user completes a segmentation polygon with at least three vertices and saves
- **THEN** a subsequent load shows that segmentation region on the canvas
