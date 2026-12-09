# Project 05 — Go API with a minimal runtime image

> **सरल हिन्दी:** Go app को पहले compiler वाले stage में बनाओ और final image में सिर्फ चलने वाली binary रखो.

**Professional English:** Compile a small Go HTTP service in a multi-stage build and run only its static executable as a non-root process in a minimal runtime image.

## Build and run

```sh
docker build --pull --tag pathshala-go-api:dev .
docker run --rm --name pathshala-go-api \
  --read-only --cap-drop=ALL \
  --security-opt no-new-privileges:true \
  --memory=128m --cpus=0.5 --pids-limit=64 \
  -p 127.0.0.1:8083:8080 pathshala-go-api:dev
```

In another terminal, try `curl --fail http://127.0.0.1:8083/` and
`curl --fail http://127.0.0.1:8083/healthz`. The image's built-in health check
calls the binary's health-check mode; no shell or curl is added to the runtime.

## Production review

- The builder and runtime images are configurable build arguments. Resolve and
  supply approved digests in release CI; do not treat tags as immutable.
- The final stage contains no compiler, shell or package manager.
- The server uses bounded HTTP timeouts, JSON logs and graceful SIGTERM shutdown.
- The service binds inside the container; this local lab publishes only to
  loopback.
- Run vulnerability and policy scans, generate SBOM/provenance, and promote the
  same reviewed digest between environments.

This is a teaching service, not an enterprise deployment by itself. Add
application authentication, authorization, TLS at the approved ingress,
monitoring, SLOs and a tested rollout/rollback process for a real service.

### Official reading

- [Docker build best practices](https://docs.docker.com/build/building/best-practices/)
- [Docker multi-stage builds](https://docs.docker.com/build/building/multi-stage/)
- [Distroless images](https://github.com/GoogleContainerTools/distroless)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
