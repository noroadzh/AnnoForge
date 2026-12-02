# Design

Hand-rolled Prometheus exposition (no `prometheus_client`). Metrics route uses DB session like ready; counts `prelabel_jobs` grouped by `status`. Failures on DB → still emit `annoforge_up 1` and omit gauges or zero them — prefer 200 with available series.

Also patch README + audit tests outside delta specs (docs/hygiene).
