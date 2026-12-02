## ADDED Requirements

### Requirement: Member can export VOC annotation zip
The system SHALL provide a Pascal VOC XML zip for image bbox annotations when image dimensions are known.

#### Scenario: Zip contains XML for sized bbox image
- **WHEN** a member downloads VOC zip for a project with sized image bboxes
- **THEN** the archive includes Annotations/*.xml with object bndbox elements
