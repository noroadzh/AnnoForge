# label-schema Specification

## Purpose
Lets project members read and update a versioned label schema that defines labels available for annotation in a project.

## Requirements

### Requirement: Project member can get and put label schema
The system SHALL allow an authenticated project member to retrieve and replace the project's label schema definition JSON, incrementing schema version on put.

#### Scenario: Put then get schema
- **WHEN** a member puts a label schema definition for an accessible project
- **THEN** a subsequent get returns that definition and a version of at least 1

### Requirement: Project label schema may list allowed annotation types
The project label schema definition MAY include `annotation_types` as a list of modality or tool identifiers. Admins SHALL be able to edit this list in project settings. When non-empty, the create-task UI SHOULD limit modality choices to that list.

#### Scenario: Admin saves annotation types
- **WHEN** an admin saves annotation_types on the label schema
- **THEN** a subsequent get returns those types in definition_json
