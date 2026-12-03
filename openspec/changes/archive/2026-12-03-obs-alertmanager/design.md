# Design: obs-alertmanager

Parent: `docs/superpowers/specs/2026-12-03-optional-enhancements-program-design.md` §2.

## Decisions

1. Receiver `default` with **no** notification integrations (blackhole) — firing visible in Alertmanager UI only; SMTP later in O3.
2. Prometheus `alerting.alertmanagers` → `alertmanager:9093`.
3. Compose service `alertmanager` on profile `obs`, port 9093, mount `alertmanager.yml`.
4. Prometheus `depends_on: [api, alertmanager]`.

## Non-Goals

HA, PagerDuty, real email, new alert rules.
