# audit-log Spec Delta

## ADDED Requirements

### Requirement: System records project membership audits
When an admin adds a member, changes a member role, or removes a member, the system SHALL append audit events `member.add`, `member.role`, or `member.remove` with actor and project metadata.

#### Scenario: Add member audited
- **WHEN** an admin adds a member by email
- **THEN** an audit event with action `member.add` is stored
