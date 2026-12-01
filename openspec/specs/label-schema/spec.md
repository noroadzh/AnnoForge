# label-schema Specification

## Purpose
Lets project members read and update a versioned label schema that defines labels available for annotation in a project.

## Requirements

### Requirement: Project member can get and put label schema
The system SHALL allow an authenticated project member to retrieve and replace the project's label schema definition JSON, incrementing schema version on put.

#### Scenario: Put then get schema
- **WHEN** a member puts a label schema definition for an accessible project
- **THEN** a subsequent get returns that definition and a version of at least 1
