# web-text-annotator Specification

## Purpose

Allow annotators to add classification and character span annotations for text tasks without using the image canvas.

## Requirements

### Requirement: User can create a text task with body text
The web app SHALL allow creating a task with modality `text` and store a text body for annotation.

#### Scenario: Create text task
- **WHEN** a user creates a text task with body content
- **THEN** the task is created with modality text and the body is available when opening the annotator

### Requirement: User can perform classification and span text annotation
The web app SHALL provide a text annotator for text modality tasks that can add classification and span annotations and save them via the task annotations API.

#### Scenario: Save classification
- **WHEN** a user adds a classification label on a text task and saves
- **THEN** the annotation set includes a persisted classification item

#### Scenario: Save span
- **WHEN** a user adds a span with start and end offsets and saves
- **THEN** the annotation set includes a span item with those offsets

### Requirement: User can create a span from a text selection
The text annotator SHALL allow creating a `span` annotation from the current character selection within the task body text, using the active label id and UTF-16 code unit offsets consistent with existing manual span inputs.

#### Scenario: Add span from selection
- **WHEN** the user selects a non-empty range inside the body text and chooses to add a span from selection while not read-only
- **THEN** the annotation list gains a `span` item whose `payload.start`/`payload.end` match that selection

#### Scenario: Read-only blocks selection span
- **WHEN** the annotator is read-only
- **THEN** the user SHALL NOT be able to add a span from selection

### Requirement: Existing spans are highlighted in the body
The text annotator SHALL visually highlight regions of the body that correspond to existing `span` annotations.

#### Scenario: Span region is distinguishable
- **WHEN** one or more valid spans exist for the body text
- **THEN** those character ranges are visually distinguished in the body display
