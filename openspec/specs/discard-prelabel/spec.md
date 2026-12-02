# discard-prelabel Specification

## Purpose

Lets annotators discard model candidate annotations on a task without accepting them into the human draft set.

## Requirements

### Requirement: Member can discard prelabel candidates
The system SHALL provide an endpoint that removes annotations with `status` candidate on an accessible task for users with at least annotator role. The request MAY list annotation ids to discard; when omitted, all candidates on the task SHALL be discarded. The task annotation version SHALL increment when at least one candidate is removed. If no matching candidates exist, the system SHALL reject the request.

#### Scenario: Discard all candidates
- **WHEN** a member calls discard-prelabel on a task that has candidate annotations with an empty body
- **THEN** those candidate annotations are removed and the annotation version increments

#### Scenario: No candidates to discard
- **WHEN** a member calls discard-prelabel and there are no matching candidates
- **THEN** the system returns a validation error and does not change the version
