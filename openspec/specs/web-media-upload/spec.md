# web-media-upload Specification

## Purpose

Lets authenticated users upload image files from the project UI to create tasks with stored media keys ready for annotation.

## Requirements

### Requirement: User can upload an image to create a task
The web application SHALL provide a project-scoped upload control that posts the file to the media upload API and shows the resulting task in the task list.

#### Scenario: Upload adds task
- **WHEN** an authenticated project annotator uploads an image file on the project page
- **THEN** a new task appears in that project's task list
