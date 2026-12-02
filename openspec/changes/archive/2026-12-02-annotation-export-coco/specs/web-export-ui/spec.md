# Spec Delta

## ADDED Requirements

### Requirement: Member can download COCO export JSON
The web application SHALL provide a control on the project settings export tab that fetches the project COCO export endpoint and downloads the JSON file to the user's device. The existing annotations JSON download control SHALL remain available.

#### Scenario: Download COCO export
- **WHEN** a project member clicks the COCO export control on the project settings export tab
- **THEN** the browser downloads a JSON document from the COCO export endpoint
