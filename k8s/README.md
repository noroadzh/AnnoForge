# AnnoForge Kubernetes（起步清单）

面向开发的清单，命名空间 `annoforge`。**未**按生产加固。

## 构建镜像

在仓库根目录（Docker / Podman）：

```bash
docker build -t annoforge/api:dev ./server/api
docker build -t annoforge/ml:dev ./server/ml
docker build -t annoforge/web:dev ./web
```

kind 环境：

```bash
kind load docker-image annoforge/api:dev annoforge/ml:dev annoforge/web:dev
```

## 应用

```bash
kubectl apply -k k8s/
kubectl -n annoforge rollout status deploy/api
kubectl -n annoforge get pods,svc
```

Web NodePort：`http://localhost:30080`（kind / minikube 可能需要 port-forward）：

```bash
kubectl -n annoforge port-forward svc/web 8080:80
```

## 说明

- **`secret.dev.yaml` 仅限开发。** 共享或生产集群前务必替换所有密码 / `JWT_SECRET`。优先 sealed-secrets 或外部 Secret；勿提交真实密钥。
- 集群内 Postgres / Redis / MinIO 仅用于演示；正式环境建议托管服务。
- Web 的 nginx 将 `/api` 代理到 Service `api:8000`。
- 另见仓库根 `.env.example` 与 [`docs/04-运维与运营/README.md`](../docs/04-运维与运营/README.md)。
