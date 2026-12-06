# Project 03 — Multi-service application design

> **सरल हिन्दी:** API और database दो अलग services हैं। उन्हें एक private
> network पर नाम से बात कराओ और database का data सुरक्षित रखो.

**Professional English:** Design a Compose application with an API and
database, service-name discovery, health-aware startup, persistent data, and a
tested backup and restore process.

## Goal

Design and run an application API with a database using Compose. This is a
guided build brief: select a maintained API/database stack you understand, then
implement the acceptance criteria rather than copying an unreviewed deployment
recipe.

## Required design

- Two services: an API and a database, on a user-defined Compose network.
- API connects to the database using the service name and container port—not a
  hard-coded IP or published database port.
- Database data uses a named volume and survives API/database container
  recreation.
- Readiness is handled with a database health check plus application retry
  behavior; `depends_on` alone is not application-level resilience.
- Credentials are not committed, placed in Dockerfile `ARG`/`ENV`, or printed
  into logs. Use Compose secrets for a local lab where supported, or an approved
  external secrets manager for the target environment.
- Publish only the API port needed for local testing, bound to loopback.
- Define backup, restore, schema migration and data deletion behavior.

## Suggested build sequence

1. Start the database alone and verify its health.
2. Add the API and test service-name DNS and connection failure/retry behavior.
3. Recreate containers and verify persistent data.
4. Test invalid credentials, unavailable database, and a clean restore.
5. Inspect effective Compose config, ports, networks, mounts and container user.

## Acceptance criteria

- App/API can be used from the host without exposing the database port.
- API-to-database communication uses Compose service discovery.
- Data remains after container recreation and after `docker compose down`.
- Backup can be restored in a disposable lab and verified.
- Secrets and production endpoints are absent from Git.

## Cleanup

Check `docker compose ps` and volume names. `docker compose down` preserves named
volumes; deleting a volume destroys its data. Run destructive cleanup only for
this disposable project after verifying the exact project volume.

### Official reading

- [Compose networking](https://docs.docker.com/compose/how-tos/networking/)
- [Compose secrets](https://docs.docker.com/compose/how-tos/use-secrets/)
- [Compose startup order](https://docs.docker.com/compose/how-tos/startup-order/)
- [Docker volumes](https://docs.docker.com/engine/storage/volumes/)
