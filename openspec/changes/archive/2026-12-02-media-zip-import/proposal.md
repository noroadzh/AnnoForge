# Proposal: media-zip-import

## Why

F-PRJ-02 expects batch import. Client loops uploads work; server zip import is the missing batch path.

## What Changes

- `POST /projects/{id}/media/import-zip` accepts a zip, extracts image/video members, stores each, creates tasks
- Response lists created tasks + skipped names
- API test with in-memory zip
- Optional web button later (API-first this slice; tiny UI if cheap)

## Out of Scope

- Nested zip; cloud async huge archives; folder-as-dataset schemas
