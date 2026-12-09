# Project 03 — Multi-service PostgreSQL application

> **सरल हिन्दी:** API और database दो अलग services हैं। उन्हें एक private
> network पर नाम से बात कराओ और database का data सुरक्षित रखो.

**Professional English:** Build a Compose application with an API, PostgreSQL,
service-name discovery, health-aware startup, a one-off migration job, secret
files, and persistent database storage.

## Goal

Run a small counter API backed by PostgreSQL. The API and database communicate
on an internal network; only the API port is published to host loopback.

## Provide a local-only secret

Compose reads `DB_PASSWORD` from the host environment and mounts it only into
the database and API containers as `/run/secrets/db_password`. For this
single-host lab, provide a disposable value through a local secret manager or
an interactive shell prompt; do not put it in a tracked file, command line,
Dockerfile, or committed `.env`. Compose environment-sourced secrets are not
supported by `docker stack deploy`; production deployments should use the
platform's approved secret manager and delivery mechanism.

## Build and run

```bash
read -rsp 'Disposable local database password: ' DB_PASSWORD
export DB_PASSWORD
docker compose config
docker compose up --build --detach
docker compose ps
curl --fail http://127.0.0.1:8081/healthz
curl --fail http://127.0.0.1:8081/
curl --fail http://127.0.0.1:8081/api/visits
unset DB_PASSWORD
```

The migration job creates the small demonstration schema before the API starts.
`depends_on` health/completion conditions improve startup order; the API still
handles temporary database failures. The database has no published host port.

## What to inspect

- Confirm only the API port is published and both services use the private
  `backend` network.
- Inspect container users, health, resource limits, logs, mounted secret and
  named database volume.
- Recreate the API and verify the counter remains in PostgreSQL.
- In a disposable copy, test an invalid secret and an unavailable database.
- Practice a backup/restore with disposable data before changing volumes.

## Cleanup

This keeps the named database volume. Before removing it, inspect the exact
project volume and confirm the data is disposable or backed up. Unset the
environment variable after the Compose commands complete.

## Production boundary

This Compose project is a single-host learning example, not a production
database service. For enterprise deployment, use an approved managed database
or supported HA design, external secret management, tested backups/restores,
schema migration controls, immutable image digests, scanning, monitoring, and a
reviewed availability/rollback plan.

### Official reading

- [Compose networking](https://docs.docker.com/compose/how-tos/networking/)
- [Compose secrets](https://docs.docker.com/compose/how-tos/use-secrets/)
- [Compose startup order](https://docs.docker.com/compose/how-tos/startup-order/)
- [Docker volumes](https://docs.docker.com/engine/storage/volumes/)
- [Docker build secrets](https://docs.docker.com/build/building/secrets/)
- [Docker build best practices](https://docs.docker.com/build/building/best-practices/)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
