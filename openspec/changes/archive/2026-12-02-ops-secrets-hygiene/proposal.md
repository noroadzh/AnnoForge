# Proposal: ops-secrets-hygiene

## Why
NFR-04+ calls out production secret hygiene; Compose/K8s still ship obvious demo passwords without a root `.env.example` checklist.

## What Changes
Root `.env.example`; ops README secrets checklist; louder k8s secret.dev warnings.

## Non-Goals
Vault/KMS integration, automatic rotation jobs.
