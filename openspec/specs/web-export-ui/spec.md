# web-export-ui Specification

## Purpose

Lets project members download the project annotation export JSON from the web UI.

## Requirements

### Requirement: Member can download annotation export JSON
The web application SHALL provide a control that fetches the project annotation export endpoint and downloads the JSON file to the user's device.

#### Scenario: Download export
- **WHEN** a project member clicks export on the project settings export tab
- **THEN** the browser downloads a JSON document containing the export payload
