# web-export-ui Specification

## Purpose

Lets project members download the project annotation export JSON from the web UI.

## Requirements

### Requirement: Member can download annotation export JSON
The web application SHALL provide a control that fetches the project annotation export endpoint and downloads the JSON file to the user's device.

#### Scenario: Download export
- **WHEN** a project member clicks export on the project settings export tab
- **THEN** the browser downloads a JSON document containing the export payload

### Requirement: Member can download COCO export JSON
The web application SHALL provide a control on the project settings export tab that fetches the project COCO export endpoint and downloads the JSON file to the user's device. The existing annotations JSON download control SHALL remain available.

#### Scenario: Download COCO export
- **WHEN** a project member clicks the COCO export control on the project settings export tab
- **THEN** the browser downloads a JSON document from the COCO export endpoint
