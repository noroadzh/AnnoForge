# Spec Delta

## MODIFIED Requirements

### Requirement: User can open a task annotator with an image backdrop
The web application SHALL provide a task annotation page that displays an image backdrop. Resolution order SHALL be: Image URL override if set; else task `media_key` when it is an `http(s)` URL; else authenticated fetch of the task media endpoint turned into an object URL; else the placeholder image.

#### Scenario: Open annotator from task navigation
- **WHEN** an authenticated user opens the annotator route for an accessible task
- **THEN** the page shows a canvas area with an image backdrop suitable for drawing boxes

#### Scenario: Stored media loads via media endpoint
- **WHEN** the task media_key is not an http(s) URL and the media endpoint returns bytes
- **THEN** the canvas uses those bytes as the backdrop
