# media-upload Specification

## Purpose
Allows uploading media bytes for a project, storing them via the configured media backend and creating or updating task media_key references.

## Requirements

### Requirement: Member can upload media and create a task
The system SHALL allow an authenticated project member to upload a file, store it with the media backend, and create a task referencing the stored media_key.

#### Scenario: Upload image creates task
- **WHEN** a member uploads an image file to the project media upload endpoint
- **THEN** the response includes a task id and a non-empty media_key
