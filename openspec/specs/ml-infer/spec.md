# ml-infer Specification

## Purpose
Provides an independent ML FastAPI service that declares available models and returns candidate annotation DTOs without owning business persistence.

## Requirements

### Requirement: ML service exposes health and model list
The ML service SHALL expose a health endpoint and a models listing that includes at least a mock adapter.

#### Scenario: List models includes mock
- **WHEN** a client calls the models endpoint
- **THEN** the response includes a mock model entry

### Requirement: Model list reports stub or real mode
The ML models list SHALL include a `mode` field of `stub` or `real` for adapters that support it so clients can display whether weights are active.

#### Scenario: Listed models include mode
- **WHEN** a client fetches the models list
- **THEN** YOLO/SAM/LLM entries include a mode string

### Requirement: ML infer returns candidate annotation DTOs
The ML service SHALL accept infer requests and return annotation-shaped objects without writing to the business database.

#### Scenario: Mock infer for image
- **WHEN** a client posts an infer request with the mock model and an image modality input
- **THEN** the response contains one or more annotation DTOs with type bbox
- **AND** the ML service does not persist business project or task records

### Requirement: Models list includes yolo-detect
The ML service SHALL list a `yolo-detect` model alongside the mock adapter, and MAY include metadata indicating whether YOLO is running in real or stub mode.

#### Scenario: List includes yolo
- **WHEN** a client calls the models endpoint
- **THEN** the response includes a `yolo-detect` entry

### Requirement: YOLO infer uses embedded image bytes
The ML service SHALL accept infer requests for `yolo-detect` that include image bytes in `inputs[].extra.image_b64`, decode them, and return bbox candidate annotation DTOs without writing to the business database.

#### Scenario: Stub infer with image bytes
- **WHEN** a client posts infer with model `yolo-detect` and a valid `image_b64` for an image input while stub mode is active
- **THEN** the response contains one or more bbox annotation DTOs whose geometry depends on the decoded image dimensions
- **AND** those dimensions are not the mock adapter’s fixed box alone

#### Scenario: Missing image bytes
- **WHEN** a client posts infer with model `yolo-detect` without usable `image_b64`
- **THEN** the service returns a clear client error (or empty annotations with an explicit error detail) and does not invent a mock-style fixed box silently

### Requirement: Models list includes sam-segment
The ML service SHALL list a `sam-segment` model and MAY include metadata indicating stub or real mode.

#### Scenario: List includes sam
- **WHEN** a client calls the models endpoint
- **THEN** the response includes a `sam-segment` entry

### Requirement: SAM infer returns polygon candidates from image bytes
The ML service SHALL accept infer requests for `sam-segment` with `inputs[].extra.image_b64`, and SHALL return candidate annotations with `ann_type` polygon and a points payload derived from the image (in stub mode, geometry depends on image dimensions).

#### Scenario: Stub sam infer
- **WHEN** a client posts infer with model `sam-segment` and a valid `image_b64` while stub mode is active
- **THEN** the response contains one or more polygon annotation DTOs with at least three points
- **AND** the service does not write business DB records

#### Scenario: Missing image bytes for sam
- **WHEN** a client posts infer with model `sam-segment` without usable `image_b64`
- **THEN** the service returns a clear client error

### Requirement: Models list includes llm-preference
The ML service SHALL list an `llm-preference` model and MAY include stub mode metadata.

#### Scenario: List includes llm-preference
- **WHEN** a client calls the models endpoint
- **THEN** the response includes an `llm-preference` entry

### Requirement: LLM preference stub returns preference_pair candidates
The ML service SHALL accept infer requests for `llm-preference` and return candidate annotations with `ann_type` preference_pair and a payload containing pairwise preference fields, without writing to the business database.

#### Scenario: Stub llm preference infer
- **WHEN** a client posts infer with model `llm-preference`
- **THEN** the response contains one or more preference_pair annotation DTOs
- **AND** the service does not write business DB records
