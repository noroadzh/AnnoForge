# Spec Delta

## ADDED Requirements

### Requirement: Task media backdrop is decoded off the main thread
When the annotator loads task media bytes (authenticated media endpoint / object blob) as the canvas backdrop, the web application SHALL decode those bytes to an image bitmap using a Web Worker (`createImageBitmap` or equivalent) and SHALL apply the transferred bitmap to the Fabric canvas on the main thread. Authenticated media fetch SHALL remain on the main thread. If Worker decode fails, the application SHALL fall back to the existing URL-based backdrop path without blocking annotation.

#### Scenario: Task media uses Worker decode
- **WHEN** an annotator opens a task whose backdrop comes from fetched task media bytes
- **THEN** those bytes are decoded in a Web Worker before the canvas background is set from the resulting bitmap

#### Scenario: Worker decode failure falls back
- **WHEN** Worker image decode fails for task media bytes
- **THEN** the annotator still shows a backdrop via the URL/`fromURL` fallback path when possible
