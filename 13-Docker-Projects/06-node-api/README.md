# Project 06 — Node.js API with a non-root runtime

> **सरल हिन्दी:** छोटा API चलाओ, पर उसे root user न दो; केवल जरूरत का source और built-in Node features image में रखो.

**Professional English:** Run a dependency-free Node HTTP service as the image's unprivileged user, with bounded request timeouts, JSON logs, a health check, and graceful termination.

## Build and run

```sh
docker build --pull --tag pathshala-node-api:dev .
docker run --rm --name pathshala-node-api \
  --read-only --cap-drop=ALL \
  --security-opt no-new-privileges:true \
  --memory=128m --cpus=0.5 --pids-limit=64 \
  -p 127.0.0.1:8084:3000 pathshala-node-api:dev
```

Check `http://127.0.0.1:8084/` and `http://127.0.0.1:8084/healthz`. The health
check uses Node itself; no curl binary or package installation is needed.

## Production review

- The `.dockerignore` excludes local dependencies, secrets and build output.
- The runtime uses the official Node image's non-root user and writes no files.
- The Dockerfile uses exec form, reports health, and forwards SIGTERM to Node.
- Release CI should supply a reviewed base-image digest and scan the resulting
  image; tags alone are mutable.
- Add authentication, authorization, ingress/TLS, rate controls, monitoring,
  and deployment/rollback policy before serving real users.

This example demonstrates image and process controls; a hardened Dockerfile
does not make the application or its hosting platform production-ready by
itself.

### Official reading

- [Docker build best practices](https://docs.docker.com/build/building/best-practices/)
- [Dockerfile reference](https://docs.docker.com/reference/dockerfile/)
- [Docker health checks](https://docs.docker.com/reference/dockerfile/#healthcheck)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
