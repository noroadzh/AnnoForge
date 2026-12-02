# web-label-schema-ui Specification

## Purpose

Lets project admins view and save the project label schema definition from the web UI.

## Requirements

### Requirement: User can view and save label schema labels
The web application SHALL load the project label schema and SHALL allow saving an updated definition that includes a labels list with id and name fields via the label-schema API.

#### Scenario: Save labels
- **WHEN** an admin saves a labels list on the project settings labels tab
- **THEN** a subsequent load shows the saved labels
