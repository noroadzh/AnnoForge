# Spec Delta: web-media-upload

## ADDED Requirements

### Requirement: User can upload multiple images in one selection
The web application SHALL allow selecting multiple image files on the project page and SHALL upload each file via the existing media upload API, creating a task per successful upload.

#### Scenario: Multi-file upload
- **WHEN** an authenticated project annotator selects multiple image files on the project page
- **THEN** each successful upload results in a corresponding task in the task list after refresh

### Requirement: Partial upload failures are reported without discarding successes
The web application SHALL continue uploading remaining files after an individual failure and SHALL report which files failed while retaining successfully created tasks.

#### Scenario: One file fails mid-batch
- **WHEN** one file in a multi-file selection fails to upload and others succeed
- **THEN** the application reports the failure
- **AND** successful tasks remain available in the project task list
