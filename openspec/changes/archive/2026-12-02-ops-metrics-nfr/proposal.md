# Proposal: ops-metrics-nfr

## Why
NFR-06 asks for async job traceability and a path to metrics/logs in ops docs. Health/ready already cover NFR-03 partially; scrapable metrics close the observability gap without a full stack.

## What Changes
- `GET /metrics` Prometheus text on main API: `annoforge_up` + prelabel job gauges by status
- Ops README section: NFR status, scrape `/metrics`, job GET for tracing
- Hygiene: API README routes (DELETE project, VOC zip); audit asserts for delete/VOC

## Non-Goals
Full Prometheus/Grafana deploy, APM, NFR-01 load benches in CI, new Python deps.
