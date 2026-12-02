# Proposal: k8s-minimal

## Why

SRS M4: after Compose, ship Kubernetes manifests so services can be deployed as separate Deployments.

## What Changes

- `k8s/` namespace, ConfigMap/Secret examples, Deployments+Services for postgres, redis, minio, api, worker, ml, web
- Ops README section for build/load/apply (kind/minikube oriented)
- OpenSpec capability for k8s-minimal

## Out of Scope

- Helm chart; HPA; NetworkPolicy; cert-manager TLS; production secrets manager
