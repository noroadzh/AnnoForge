# k8s-minimal 规格

## 目的

提供 AnnoForge 服务的 Kubernetes 起步清单，供运维在 Docker Compose 之外部署。

## 需求

### 需求：仓库包含核心服务的 Kubernetes 清单
仓库应在 `k8s/` 下包含覆盖 api、worker、ml、web 及本地依赖服务（postgres、redis、minio）的 Kubernetes 清单，并附 ConfigMap/Secret 示例。

#### 场景：清单存在
- **当** 运维人员检查 `k8s/`
- **则** 存在 api、worker、ml、web 的 Deployment 与 Service 定义