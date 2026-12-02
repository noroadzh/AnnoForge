# k8s-minimal Specification

## Purpose

Provides starter Kubernetes manifests for AnnoForge services so operators can deploy beyond Docker Compose.

## Requirements

### Requirement: Repository includes Kubernetes manifests for core services
The repository SHALL include Kubernetes manifests under `k8s/` covering api, worker, ml, web, and local dependency services (postgres, redis, minio) with ConfigMap/Secret examples.

#### Scenario: Manifests present
- **WHEN** an operator inspects `k8s/`
- **THEN** Deployment and Service definitions exist for api, worker, ml, and web
