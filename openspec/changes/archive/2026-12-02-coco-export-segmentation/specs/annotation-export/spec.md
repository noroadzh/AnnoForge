# Spec Delta: annotation-export

## MODIFIED Requirements

### Requirement: COCO polygon geometry mapping
The COCO export SHALL map `polygon` and `segmentation` annotations with at least three `[x,y]` points to a flat `segmentation` ring plus a derived axis-aligned `bbox` whose `area` is width times height. `segmentation` ann_type uses the same points payload as polygon (polygon approximation).

#### Scenario: Polygon maps to segmentation and outer bbox
- **WHEN** an image task has a polygon annotation with at least three points
- **THEN** the COCO annotation has a flat `segmentation` ring, a derived `bbox`, and matching `area`

#### Scenario: Segmentation ann_type maps like polygon
- **WHEN** an image task has a segmentation annotation with at least three points
- **THEN** the COCO annotation is included with the same mapping as polygon

## MODIFIED Requirements

### Requirement: Member can export project annotations as COCO JSON
The system SHALL provide a COCO export endpoint for an accessible project that returns a JSON document with `info`, `licenses`, `images`, `categories`, and `annotations`. Access SHALL require at least viewer role on the project (same as the existing annotation JSON export).

#### Scenario: COCO export includes bbox and polygon
- **WHEN** a member requests COCO export for a project that has image tasks with bbox and/or polygon annotations
- **THEN** the response includes those image tasks under `images`, mapped categories under `categories`, and corresponding COCO annotation objects with `bbox` and (for polygons) `segmentation`

#### Scenario: COCO export includes segmentation ann_type
- **WHEN** a member requests COCO export for image tasks with `ann_type` segmentation and valid points
- **THEN** those annotations appear in COCO `annotations` with polygon-style `segmentation` rings

#### Scenario: Empty project still returns valid COCO document
- **WHEN** a member requests COCO export for a project with no image tasks or no exportable geometries
- **THEN** the response is a valid COCO document with empty `images` and/or `annotations` arrays as appropriate

#### Scenario: Non-image tasks are omitted
- **WHEN** a project contains non-image modality tasks
- **THEN** those tasks do not appear in the COCO `images` list
