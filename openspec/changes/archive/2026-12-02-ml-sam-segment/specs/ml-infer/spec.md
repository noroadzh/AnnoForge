# Spec Delta: ml-infer

## ADDED Requirements

### Requirement: Models list includes sam-segment
The ML service SHALL list a `sam-segment` model and MAY include metadata indicating stub or real mode.

#### Scenario: List includes sam
- **WHEN** a client calls the models endpoint
- **THEN** the response includes a `sam-segment` entry

### Requirement: SAM infer returns polygon candidates from image bytes
The ML service SHALL accept infer requests for `sam-segment` with `inputs[].extra.image_b64`, and SHALL return candidate annotations with `ann_type` polygon and a points payload derived from the image (in stub mode, geometry depends on image dimensions).

#### Scenario: Stub sam infer
- **WHEN** a client posts infer with model `sam-segment` and valid `image_b64` while stub mode is active
- **THEN** the response contains one or more polygon annotation DTOs with at least three points
- **AND** the service does not write business DB records

#### Scenario: Missing image bytes for sam
- **WHEN** a client posts infer with model `sam-segment` without usable `image_b64`
- **THEN** the service returns a clear client error
