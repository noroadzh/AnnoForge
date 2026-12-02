# Design
Load revision by id belonging to task; call replace_annotations with expected_version from body (or current server version from client). Client sends `{version: currentVersion}`. Reuse replace_annotations so a new revision row is written.
