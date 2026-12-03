## ADDED Requirements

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
