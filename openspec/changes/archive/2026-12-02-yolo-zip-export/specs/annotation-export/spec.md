## ADDED Requirements

### Requirement: Member can download YOLO labels as a zip
The system SHALL provide a zip export containing `classes.txt` and per-image YOLO label `.txt` files for image tasks that have known dimensions and bbox annotations.

#### Scenario: Zip contains classes and label files
- **WHEN** a member downloads YOLO zip for a project with sized image bboxes
- **THEN** the archive includes classes.txt and at least one labels/*.txt with normalized lines
