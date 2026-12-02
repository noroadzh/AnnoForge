# annotation-export Specification

## Purpose

Lets project members export all task annotations in a portable JSON document for downstream use.

## Requirements

### Requirement: Member can export project annotations as JSON
The system SHALL provide an export endpoint returning tasks and their annotations for an accessible project.

#### Scenario: Export includes task annotations
- **WHEN** a member requests annotation export for a project with labeled tasks
- **THEN** the response JSON includes those tasks and annotation items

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

### Requirement: COCO categories resolve from label schema or label ids
The COCO export SHALL build `categories` from the project label schema `labels` when present (using each label's `id` as the category name source and `name` when available). When no schema labels exist, the export SHALL derive categories from distinct annotation `label_id` values found on included annotations.

#### Scenario: Categories from label schema
- **WHEN** the project has a label schema with labels and annotations use those label ids
- **THEN** each schema label appears as a COCO category

#### Scenario: Categories from annotation label ids when schema empty
- **WHEN** the project has no label schema labels but annotations have `label_id` values
- **THEN** distinct `label_id` values appear as COCO categories

### Requirement: COCO bbox geometry mapping
The COCO export SHALL map `bbox` annotations with payload `{x,y,w,h}` to COCO `bbox` `[x,y,w,h]`, empty `segmentation`, and `area` equal to `w*h`.

#### Scenario: Bbox maps to COCO bbox
- **WHEN** an image task has a bbox annotation with payload `{x,y,w,h}`
- **THEN** the COCO annotation has `bbox` `[x,y,w,h]`, empty `segmentation`, and `area` `w*h`

### Requirement: COCO polygon geometry mapping
The COCO export SHALL map `polygon` and `segmentation` annotations with at least three `[x,y]` points to a flat `segmentation` ring plus a derived axis-aligned `bbox` whose `area` is width times height. `segmentation` ann_type uses the same points payload as polygon (polygon approximation).

#### Scenario: Polygon maps to segmentation and outer bbox
- **WHEN** an image task has a polygon annotation with at least three points
- **THEN** the COCO annotation has a flat `segmentation` ring, a derived `bbox`, and matching `area`

#### Scenario: Segmentation ann_type maps like polygon
- **WHEN** an image task has a segmentation annotation with at least three points
- **THEN** the COCO annotation is included with the same mapping as polygon

### Requirement: COCO export skips invalid geometry without failing
The COCO export SHALL skip annotations that lack required geometry fields, have fewer than three polygon points, or use an unsupported `ann_type`, without failing the export. It SHALL include annotations regardless of `source` or `status`. Image `width` and `height` SHALL use positive values from task `meta_json` when present; otherwise they MAY be `0`.

#### Scenario: Invalid geometry is skipped
- **WHEN** an annotation is missing required geometry fields or has fewer than three polygon points
- **THEN** that annotation is omitted from COCO `annotations` and the export still succeeds

#### Scenario: COCO uses meta dimensions when available
- **WHEN** an image task has positive width and height in meta_json
- **THEN** the COCO image entry uses those dimensions

### Requirement: Member can export project annotations as YOLO labels
The system SHALL provide a YOLO-oriented export for an accessible project that maps image bbox annotations to normalized class-index lines when image width/height are known in task meta. Access SHALL require at least viewer role.

#### Scenario: Bbox maps to YOLO line
- **WHEN** an image task has meta width/height and a bbox annotation
- **THEN** the export includes a normalized YOLO line for that annotation under the image entry

#### Scenario: Missing dimensions skip geometry
- **WHEN** an image task lacks positive width/height
- **THEN** that task is omitted from YOLO image entries

### Requirement: Member can download YOLO labels as a zip
The system SHALL provide a zip export containing `classes.txt` and per-image YOLO label `.txt` files for image tasks that have known dimensions and bbox annotations.

#### Scenario: Zip contains classes and label files
- **WHEN** a member downloads YOLO zip for a project with sized image bboxes
- **THEN** the archive includes classes.txt and at least one labels/*.txt with normalized lines

### Requirement: Member can export VOC annotation zip
The system SHALL provide a Pascal VOC XML zip for image bbox annotations when image dimensions are known.

#### Scenario: Zip contains XML for sized bbox image
- **WHEN** a member downloads VOC zip for a project with sized image bboxes
- **THEN** the archive includes Annotations/*.xml with object bndbox elements

### Requirement: Member can export LLM preference annotations as JSON
The system SHALL provide a JSON export of preference_pair and preference_rank annotations for a project.

#### Scenario: Export includes pair choice
- **WHEN** a member downloads preferences JSON for a project with a human preference_pair
- **THEN** the response includes that pair under items with chosen value
