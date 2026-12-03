# Design

See `docs/superpowers/specs/2026-12-03-full-logging-design.md`.

Decisions: Postgres `system_logs`; platform admin only; sync logging Handler with fail-soft; audit actor_id nullable for anonymous login_fail; ml stays stdout-only in this change.
