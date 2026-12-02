## ADDED Requirements

### Requirement: Member can export project annotations as YOLO labels
The system SHALL provide a YOLO-oriented export for an accessible project that maps image bbox annotations to normalized class-index lines when image width/height are known in task meta. Access SHALL require at least viewer role.

#### Scenario: Bbox maps to YOLO line
- **WHEN** an image task has meta width/height and a bbox annotation
- **THEN** the export includes a normalized YOLO line for that annotation under the image entry

#### Scenario: Missing dimensions skip geometry
- **WHEN** an image task lacks positive width/height
- **THEN** that task is omitted from YOLO image entries (or included with empty lines — prefer omit annotations; still list? omit image)
