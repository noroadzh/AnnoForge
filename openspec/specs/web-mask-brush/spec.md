# web-mask-brush Specification

## Purpose
Image annotator support for pixel masks via canvas brush and optional PNG upload.

## Requirements

### Requirement: Image annotator provides mask brush
For image tasks, the annotator SHALL provide a mask brush mode that paints on an overlay, exports PNG base64 with width/height, and appends an `ann_type: mask` annotation. PNG file upload MAY remain as a secondary path.

#### Scenario: Brush commit adds mask annotation
- **WHEN** the annotator commits a brush stroke overlay
- **THEN** a mask annotation with `png_b64`, `width`, and `height` is added to the local annotation list
