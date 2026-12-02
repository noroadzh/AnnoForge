# Spec Delta: media-upload

## ADDED Requirements

### Requirement: Member can import a zip of media into tasks
The system SHALL accept a zip upload for a project and create one task per supported image or video member, storing each object in media storage.

#### Scenario: Zip with two images
- **WHEN** an annotator uploads a zip containing two JPEG files
- **THEN** two image tasks are created with media keys for those files

#### Scenario: Unsupported members skipped
- **WHEN** a zip contains a `.txt` file among images
- **THEN** image tasks are created and the txt member is listed as skipped
