# Project 08 — Isolated CSV batch worker

> **सरल हिन्दी:** CSV input को read-only mount से पढ़ो और report को अलग persistent volume में लिखो; worker को network या root access की जरूरत नहीं.

**Professional English:** Run a finite, non-root batch process with a read-only input bind mount, a dedicated output volume, no network, and bounded CPU/memory/PID usage.

## Run

```sh
docker compose config
docker compose run --build --rm worker
docker volume ls
```

The worker reads `input/sample.csv`, validates the required columns, and writes
`report.json` to the Compose-managed `reports` volume. Logs contain aggregate
counts only, not the source rows.

## Production review

- The root filesystem is read-only; only the declared output volume is writable.
- The input mount is read-only, the network is disabled, and all capabilities
  are dropped.
- The report is written to a temporary file and atomically renamed into place.
- The volume survives the one-off container; define retention, encryption,
  backup, ownership and export controls for real data.
- Validate file size, schema, encoding and untrusted input limits for your
  actual workload.

This sample has no network access by design. Do not mount customer data into a
learning container; production batch processing also needs job identity,
idempotency, retries, audit, retention and failure alerting.

### Cleanup

The output volume persists. Inspect the exact Compose project volume and export
or discard only this sample's report when finished; do not run broad prune
commands on a shared host.

### 📌 Author
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
