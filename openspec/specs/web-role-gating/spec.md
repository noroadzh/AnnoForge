# web-role-gating Specification

## Purpose

Enforces project membership roles in the web UI so viewers stay read-only and only admins see project administration controls.

## Requirements

### Requirement: Web UI resolves the current user's project role
The web application SHALL determine the signed-in user's role for the open project from membership data.

#### Scenario: Member role known
- **WHEN** a signed-in user opens a project they belong to
- **THEN** the UI knows whether they are viewer, annotator, or admin for that project

### Requirement: Viewer cannot perform write actions in the UI
The web application SHALL disable or hide annotation save, drawing tools that mutate, task create/upload, status edits, and prelabel triggers for viewers.

#### Scenario: Viewer opens annotator
- **WHEN** a viewer opens a task annotator
- **THEN** save, prelabel, accept/discard, and mutating tools are unavailable

### Requirement: Only admins see project administration writes
The web application SHALL restrict member management, label schema edits, and archive actions to admins (annotators may annotate but not administer).

#### Scenario: Annotator opens settings
- **WHEN** an annotator opens project settings
- **THEN** member add/role/remove, label save, and archive controls are disabled or hidden while export download remains available
