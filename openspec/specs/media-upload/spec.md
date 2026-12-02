# media-upload Specification

## Purpose
Allows uploading media bytes for a project, storing them via the configured media backend and creating or updating task media_key references.

## Requirements

### Requirement: Member can upload media and create a task
The system SHALL allow an authenticated project member to upload a file, store it with the media backend, and create a task referencing the stored media_key.

#### Scenario: Upload image creates task
- **WHEN** a member uploads an image file to the project media upload endpoint
- **THEN** the response includes a task id and a non-empty media_key

### Requirement: Member can import a zip of media into tasks
The system SHALL accept a zip upload for a project and create one task per supported image or video member, storing each object in media storage.

#### Scenario: Zip with two images
- **WHEN** an annotator uploads a zip containing two JPEG files
- **THEN** two image tasks are created with media keys for those files

#### Scenario: Unsupported members skipped
- **WHEN** a zip contains a `.txt` file among images
- **THEN** image tasks are created and the txt member is listed as skipped

### Requirement: Member can import a zip of media into tasks
The system SHALL accept a zip upload for a project and create one task per supported image or video member, storing each object in media storage.

#### Scenario: Zip with two images
- **WHEN** an annotator uploads a zip containing two JPEG files
- **THEN** two image tasks are created with media keys for those files

#### Scenario: Unsupported members skipped
- **WHEN** a zip contains a `.txt` file among images
- **THEN** image tasks are created and the txt member is listed as skipped
