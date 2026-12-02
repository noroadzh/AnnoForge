# web-text-annotator Specification

## Purpose

Lets annotators label text tasks with classification and character-span annotations without using the image canvas.

## Requirements

### Requirement: User can create a text task with body text
The web application SHALL allow creating a task with modality text and a text body stored for annotation.

#### Scenario: Create text task
- **WHEN** a user creates a text task with body content
- **THEN** the task is created with modality text and the body available when opening the annotator

### Requirement: User can classify and span-annotate text
The web application SHALL provide a text annotator for text-modality tasks that can add classification and span annotations and save them via the task annotations API.

#### Scenario: Save classification
- **WHEN** the user adds a classification label on a text task and saves
- **THEN** the annotation set includes a classification item persisted by the API

#### Scenario: Save span
- **WHEN** the user adds a span with start and end offsets and saves
- **THEN** the annotation set includes a span item with those offsets
