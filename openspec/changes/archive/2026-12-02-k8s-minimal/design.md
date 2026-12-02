# Design: k8s-minimal

Single namespace `annoforge`. Dev Secret holds JWT/DB/MinIO passwords (documented as non-prod). App images assumed built locally as `annoforge/api:dev`, `annoforge/ml:dev`, `annoforge/web:dev` (`imagePullPolicy: IfNotPresent`). Web Service NodePort 30080; api ClusterIP. Postgres/Redis/MinIO as Deployments+PVC for local demos (not HA).
