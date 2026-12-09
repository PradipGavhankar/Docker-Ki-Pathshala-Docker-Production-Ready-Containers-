# Project 02 — Persistent counter API

> **सरल हिन्दी:** एक छोटी API चलाओ, उसका counter SQLite database और named volume में बचाओ, और
> देखो कि नया container बनाने पर data कैसे बचा रहता है.

**Professional English:** Build a small Python HTTP service and run it with
Compose using a non-root identity, read-only root filesystem, health check, and
persistent named volume. SQLite transactions make increments safe across
concurrent requests to this single instance.

## Goal

Build a small Python HTTP service with no third-party packages. Run it with
Compose, serve a database-backed health endpoint, persist a request counter in
a named volume, and keep the process non-root with a read-only container
filesystem. This is a single-instance teaching project; use a managed database
and tested backup/restore for production or multi-replica workloads.

## Run

From this directory:

```sh
docker compose config
docker compose up --build --detach
docker compose ps
curl --fail http://127.0.0.1:8080/
curl --fail http://127.0.0.1:8080/healthz
curl --fail http://127.0.0.1:8080/api/visits
```

Refresh `/` and check `/api/visits` to see the count. Recreate the service:

```sh
docker compose down
docker compose up --detach
curl --fail http://127.0.0.1:8080/api/visits
```

The named volume is intentionally retained by `down`; inspect it with
`docker volume ls` and `docker volume inspect`. Do not remove it until you are
ready to discard the lab's persisted counter.

## What to inspect

- `docker compose ps` for health and state.
- `docker compose logs` for stdout/stderr.
- `docker inspect` for user, read-only root filesystem and mounts.
- `docker compose config` for the rendered Compose model.
- SQLite is suitable for this single-instance demonstration, not shared
  multi-replica writes or high-availability database service.

## Challenges

- Add a configurable greeting without baking it into the image.
- Add a second API route and test its failure behavior.
- Remove the published port and access the app from a temporary container on
  the Compose network.
- Explain which paths are writable and why the data survives container
  recreation.

## Cleanup

```sh
docker compose down
```

This keeps named volumes. To delete this disposable lab's data, verify the
project volume name first, then remove only that volume explicitly.

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
