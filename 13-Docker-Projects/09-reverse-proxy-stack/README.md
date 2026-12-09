# Project 09 — Unprivileged reverse proxy and API

> **सरल हिन्दी:** Browser पहले proxy तक आता है; proxy private Compose network पर API को request भेजता है.

**Professional English:** Compose an unprivileged Nginx reverse proxy with an internal Node API, bounded resources, loopback-only local ingress, health-aware startup, and service-name DNS.

## Run

```sh
docker compose config
docker compose up --build --detach
docker compose ps
curl --fail http://127.0.0.1:8086/
curl --fail http://127.0.0.1:8086/healthz
docker compose logs --tail 20 proxy api
```

Only the proxy publishes a host port. The API is reachable by the `api` service
name on the Compose network and is not published directly. Nginx re-resolves
the Docker service name so an API container replacement does not require
hard-coded container IPs.

## Production review

- The proxy and API run as non-root, with read-only root filesystems and dropped
  Linux capabilities.
- CPU, memory, process count and log retention are bounded in Compose.
- The Compose network is internal; the example host binding is loopback-only.
- Add TLS at an approved ingress, request authentication, rate limiting,
  trusted-proxy policy, external monitoring and an explicit availability model
  before a public deployment.
- Pin and scan both images by digest in the release pipeline.

Compose is a single-host application model, not an automatic high-availability
platform. Production ingress, certificate handling, replicas and failover must
be designed for the chosen platform.

### 📌 Author
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
