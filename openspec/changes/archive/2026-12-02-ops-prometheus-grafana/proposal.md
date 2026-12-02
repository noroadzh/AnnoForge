# Proposal: ops-prometheus-grafana

## Why
NFR-06+ still lacks a scrapable dashboard path beyond raw `/metrics`.

## What Changes
Optional Compose profile `obs` with Prometheus + Grafana; scrape `api:8000/metrics`; provision Grafana datasource; ops README how-to.

## Non-Goals
Alertmanager, multi-service SLOs, production HA Prometheus.
