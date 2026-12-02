## ADDED Requirements

### Requirement: Video prelabel sends a poster frame as image input
When building ML infer input for a video task, the system SHALL extract a still frame and provide it as `image_b64` with modality image for vision adapters.

#### Scenario: JPEG bytes labeled as video pass through
- **WHEN** video media bytes are a JPEG
- **THEN** infer input modality is image and image_b64 decodes to those bytes

#### Scenario: Audio modality is not sent as image_b64
- **WHEN** modality is audio
- **THEN** build_infer_input raises a clear ValueError
