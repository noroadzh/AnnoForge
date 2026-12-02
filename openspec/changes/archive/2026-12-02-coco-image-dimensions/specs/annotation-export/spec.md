# Spec Delta: annotation-export

## MODIFIED Requirements

### Requirement: COCO export skips invalid geometry without failing
The COCO export SHALL skip annotations that lack required geometry fields, have fewer than three polygon points, or use an unsupported `ann_type`, without failing the export. It SHALL include annotations regardless of `source` or `status`. Image `width` and `height` SHALL use positive values from task `meta_json` when present; otherwise they MAY be `0`.

#### Scenario: Invalid geometry is skipped
- **WHEN** an annotation is missing required geometry fields or has fewer than three polygon points
- **THEN** that annotation is omitted from COCO `annotations` and the export still succeeds

#### Scenario: COCO uses meta dimensions when available
- **WHEN** an image task has positive width and height in meta_json
- **THEN** the COCO image entry uses those dimensions
