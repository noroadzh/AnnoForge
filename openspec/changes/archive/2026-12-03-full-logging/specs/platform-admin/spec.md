## ADDED Requirements

### Requirement: Admin console shows system logs
The platform admin web console SHALL provide a System logs view that loads `/admin/system-logs` with optional level filter and refresh.

#### Scenario: Admin opens system logs
- **WHEN** a platform admin opens `/admin`
- **THEN** they can view a System logs table populated from the admin API
