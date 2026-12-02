# AnnoForge Kubernetes (starter)

Dev-oriented manifests for namespace `annoforge`. Not production-hardened.

## Build images

From repo root (Docker/Podman):

```bash
docker build -t annoforge/api:dev ./server/api
docker build -t annoforge/ml:dev ./server/ml
docker build -t annoforge/web:dev ./web
```

For kind:

```bash
kind load docker-image annoforge/api:dev annoforge/ml:dev annoforge/web:dev
```

## Apply

```bash
kubectl apply -k k8s/
kubectl -n annoforge rollout status deploy/api
kubectl -n annoforge get pods,svc
```

Web NodePort: `http://localhost:30080` (kind/minikube may need port-forward):

```bash
kubectl -n annoforge port-forward svc/web 8080:80
```

## Notes

- **`secret.dev.yaml` is DEV ONLY.** Replace every password/`JWT_SECRET` before any shared or production cluster. Prefer sealed-secrets / external Secret stores; do not commit real values.
- Postgres/Redis/MinIO in-cluster are for demos; prefer managed services in real envs.
- Web nginx proxies `/api` to Service `api:8000`.
- See also repo-root `.env.example` and [`docs/04-运维与运营/README.md`](../docs/04-运维与运营/README.md).
