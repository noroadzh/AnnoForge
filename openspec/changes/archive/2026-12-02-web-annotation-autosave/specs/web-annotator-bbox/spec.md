# Spec Delta: web-annotator-bbox

## ADDED Requirements

### Requirement: Dirty annotations autosave after a short idle
The web annotator SHALL automatically persist dirty annotation changes after a short debounce when the user has annotate permission, unless a version conflict or in-flight load/save is active.

#### Scenario: Autosave after edit
- **WHEN** the annotator edits shapes or text annotations and stops changing them briefly
- **THEN** the application saves annotations via the annotations API without requiring an explicit Save click
