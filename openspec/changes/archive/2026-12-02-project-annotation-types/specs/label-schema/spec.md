## ADDED Requirements

### Requirement: Project label schema may list allowed annotation types
The project label schema definition MAY include `annotation_types` as a list of modality or tool identifiers. Admins SHALL be able to edit this list in project settings. When non-empty, the create-task UI SHOULD limit modality choices to that list.

#### Scenario: Admin saves annotation types
- **WHEN** an admin saves annotation_types on the label schema
- **THEN** a subsequent get returns those types in definition_json
