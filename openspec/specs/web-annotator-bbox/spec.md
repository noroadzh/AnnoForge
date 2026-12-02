# web-annotator-bbox Specification

## Purpose

Enables annotators to draw and edit axis-aligned bounding boxes on an image in the browser and persist them to the task annotation API with optimistic versioning.

## Requirements

### Requirement: User can open a task annotator with an image backdrop
The web application SHALL provide a task annotation page that displays an image backdrop. Resolution order SHALL be: Image URL override if set; else task `media_key` when it is an `http(s)` URL; else authenticated fetch of the task media endpoint turned into an object URL; else the placeholder image.

#### Scenario: Open annotator from task navigation
- **WHEN** an authenticated user opens the annotator route for an accessible task
- **THEN** the page shows a canvas area with an image backdrop suitable for drawing boxes

#### Scenario: Stored media loads via media endpoint
- **WHEN** the task media_key is not an http(s) URL and the media endpoint returns bytes
- **THEN** the canvas uses those bytes as the backdrop

### Requirement: User can draw select and delete labeled bboxes
The web application SHALL let the user draw axis-aligned bounding boxes, assign the current label id string, select existing boxes, and delete selected boxes locally before save.

#### Scenario: Draw a labeled box
- **WHEN** the user draws a bbox while a current label id is set
- **THEN** the box appears on the canvas associated with that label id

### Requirement: User can load and save annotations with version checks
The web application SHALL load annotations from the task annotations API and SHALL save the full annotation set with the known version; on version conflict the application SHALL surface an error and offer reload without silently overwriting.

#### Scenario: Save succeeds and bumps version
- **WHEN** the user saves annotations with the current version and the API accepts the write
- **THEN** the local version updates to the response version

#### Scenario: Version conflict on save
- **WHEN** the API rejects the save due to a version conflict
- **THEN** the application shows a conflict error and does not claim the save succeeded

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

### Requirement: Task media backdrop is decoded off the main thread
When the annotator loads task media bytes (authenticated media endpoint / object blob) as the canvas backdrop, the web application SHALL decode those bytes to an image bitmap using a Web Worker (`createImageBitmap` or equivalent) and SHALL apply the transferred bitmap to the Fabric canvas on the main thread. Authenticated media fetch SHALL remain on the main thread. If Worker decode fails, the application SHALL fall back to the existing URL-based backdrop path without blocking annotation.

#### Scenario: Task media uses Worker decode
- **WHEN** an annotator opens a task whose backdrop comes from fetched task media bytes
- **THEN** those bytes are decoded in a Web Worker before the canvas background is set from the resulting bitmap

#### Scenario: Worker decode failure falls back
- **WHEN** Worker image decode fails for task media bytes
- **THEN** the annotator still shows a backdrop via the URL/`fromURL` fallback path when possible

### Requirement: Dirty annotations autosave after a short idle
The web annotator SHALL automatically persist dirty annotation changes after a short debounce when the user has annotate permission, unless a version conflict or in-flight load/save is active.

#### Scenario: Autosave after edit
- **WHEN** the annotator edits shapes or text annotations and stops changing them briefly
- **THEN** the application saves annotations via the annotations API without requiring an explicit Save click

### Requirement: User can draw segmentation polygons
The web application SHALL provide a segmentation tool that draws closed polygons and persists them as annotations with `ann_type` segmentation and a points payload in image coordinates (polygon approximation; not pixel masks).

#### Scenario: Draw and save segmentation
- **WHEN** the user completes a segmentation polygon with at least three vertices and saves
- **THEN** a subsequent load shows that segmentation region on the canvas
