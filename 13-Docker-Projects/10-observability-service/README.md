# Project 10 — Multi-platform service with bounded metrics

> **सरल हिन्दी:** Service requests गिने और metrics endpoint दे; labels सीमित रखो ताकि monitoring system में अनगिनत नई series न बनें.

**Professional English:** Build a multi-platform Go service that exposes a health endpoint and Prometheus text metrics with bounded-cardinality labels, structured logs, and a minimal non-root runtime.

## Build and run locally

```sh
docker build --pull --tag pathshala-observable:dev .
docker run --rm --name pathshala-observable \
  --read-only --cap-drop=ALL \
  --security-opt no-new-privileges:true \
  --memory=128m --cpus=0.5 --pids-limit=64 \
  -p 127.0.0.1:8087:8080 pathshala-observable:dev
```

Generate a few requests and inspect the metrics locally:

```sh
curl --fail http://127.0.0.1:8087/
curl --fail http://127.0.0.1:8087/healthz
curl --fail http://127.0.0.1:8087/metrics
```

The counters are in memory and reset when the process restarts. They are
demonstration telemetry, not durable business data.

## Multi-platform release exercise

After authenticating to an approved registry, build and push for the platforms
your organization supports. Replace the placeholders; do not paste credentials
into commands or source:

```sh
docker buildx build \
  --platform linux/amd64,linux/arm64 \
  --tag REGISTRY/TEAM/pathshala-observable:VERSION \
  --push .
```

BuildKit provides `TARGETOS` and `TARGETARCH`; the Dockerfile cross-compiles the
Go binary for each target while using the build host's native toolchain image.
Verify both published variants and deploy the reviewed digest.

## Production review

- Keep route/status labels bounded; never attach user IDs, URLs, tokens, or other
  high-cardinality/sensitive values to metrics.
- Restrict `/metrics` to an authorized monitoring network; it is not a public
  business endpoint.
- Tune memory/CPU, scrape interval, timeouts, alerting and retention from actual
  SLOs and load tests.
- Pin builder/runtime digests, scan the image, and publish SBOM/provenance.
- Use an external metrics backend; this sample keeps counters only in process
  memory.

### Official reading

- [Docker multi-platform builds](https://docs.docker.com/build/building/multi-platform/)
- [Docker BuildKit attestations](https://docs.docker.com/build/metadata/attestations/)
- [Prometheus exposition formats](https://prometheus.io/docs/instrumenting/exposition_formats/)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
