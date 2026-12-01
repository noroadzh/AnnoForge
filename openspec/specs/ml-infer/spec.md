# ml-infer Specification

## Purpose
Provides an independent ML FastAPI service that declares available models and returns candidate annotation DTOs without owning business persistence.

## Requirements

### Requirement: ML service exposes health and model list
The ML service SHALL expose a health endpoint and a models listing that includes at least a mock adapter.

#### Scenario: List models includes mock
- **WHEN** a client calls the models endpoint
- **THEN** the response includes a mock model entry

### Requirement: ML infer returns candidate annotation DTOs
The ML service SHALL accept infer requests and return annotation-shaped objects without writing to the business database.

#### Scenario: Mock infer for image
- **WHEN** a client posts an infer request with the mock model and an image modality input
- **THEN** the response contains one or more annotation DTOs with type bbox
- **AND** the ML service does not persist business project or task records
