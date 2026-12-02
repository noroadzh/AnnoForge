# Spec Delta: local-compose

## ADDED Requirements

### Requirement: Compose includes web frontend behind nginx
The Docker Compose stack SHALL include a web service that serves the built SPA and reverse-proxies API routes (including WebSocket) to the api service.

#### Scenario: Web service defined
- **WHEN** a developer inspects docker-compose.yml
- **THEN** a web service exists that builds from web/ and exposes an HTTP port for the SPA and /api proxy
