# Spec Delta: ml-infer

## ADDED Requirements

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
