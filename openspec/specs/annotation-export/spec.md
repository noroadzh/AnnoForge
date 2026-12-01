# annotation-export Specification

## Purpose

Lets project members export all task annotations in a portable JSON document for downstream use.

## Requirements

### Requirement: Member can export project annotations as JSON
The system SHALL provide an export endpoint returning tasks and their annotations for an accessible project.

#### Scenario: Export includes task annotations
- **WHEN** a member requests annotation export for a project with labeled tasks
- **THEN** the response JSON includes those tasks and annotation items
