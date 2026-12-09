# 13 — Docker hands-on projects

Projects को इसी क्रम में करें। हर project में README को implementation brief
और checklist की तरह उपयोग करें। Real credentials, customer data या public
production endpoints का उपयोग न करें.

**Professional English:** These projects turn the roadmap into practical
container workflows, progressing from a local static site through services,
multi-stage builds, security, observability and controlled image delivery.

**पहली बार सीख रहे हैं?** पहले Project 01 करें। हर project छोटे steps में है;
किसी command का मतलब समझ न आए तो आगे बढ़ने से पहले उस module का concept पढ़ें.

| क्रम | Project | मुख्य concepts |
|---|---|---|
| 01 | [Containerized static site](./01-static-site/README.md) | Unprivileged Nginx, static content, read-only runtime |
| 02 | [Persistent counter API](./02-persistent-counter-api/README.md) | Python, SQLite transactions, non-root, health, named volume |
| 03 | [Multi-service PostgreSQL app](./03-multi-service-application/README.md) | API + PostgreSQL, migrations, secrets, DNS, health |
| 04 | [Secure image delivery pipeline](./04-secure-delivery-pipeline/README.md) | CI gates, BuildKit, scanning, attestations, digest |
| 05 | [Go API](./05-go-api/README.md) | Multi-stage compilation, distroless runtime, health, graceful stop |
| 06 | [Node.js API](./06-node-api/README.md) | Non-root Node runtime, health check, request timeouts |
| 07 | [Java API](./07-java-api/README.md) | JDK-to-JRE multi-stage build, memory-aware JVM, health |
| 08 | [Isolated batch worker](./08-batch-worker/README.md) | Read-only input, persistent output, no network, resource limits |
| 09 | [Reverse-proxy stack](./09-reverse-proxy-stack/README.md) | Nginx, Compose DNS, internal network, loopback ingress |
| 10 | [Multi-platform observability service](./10-observability-service/README.md) | Buildx, amd64/arm64, metrics, bounded labels, provenance |

Every project includes an explanatory Dockerfile. Comments explain the role of
each instruction; read the project notes before changing a base image, port,
mount, identity, or resource policy.

## Dockerfile and runtime baseline

The examples apply relevant guidance from Docker's official
[build best practices](https://docs.docker.com/build/building/best-practices/)
and [Dockerfile reference](https://docs.docker.com/reference/dockerfile/):

- Keep build contexts small with a project-specific `.dockerignore`.
- Prefer trusted, maintained base images; release pipelines should resolve and
  supply approved immutable digests instead of trusting moving tags.
- Use multi-stage builds when they separate compilers/build tools from runtime;
  simple standard-library apps do not need an artificial builder stage.
- Run as a non-root identity, use exec-form commands, and handle termination
  signals and health checks where the application supports them.
- Keep secrets out of the context, image, build arguments, environment defaults
  and logs. Use approved secret mounts or a runtime secret manager.
- Use read-only root filesystems, minimal capabilities, resource limits,
  bounded logs and only required network/port exposure where compatible.
- Scan images and dependencies, track SBOM/provenance, patch base images, and
  promote the same reviewed digest through environments.

Every Dockerfile has comments explaining its instructions. Not every control
belongs in every image; choose controls based on runtime needs and verify the
effective configuration. These labs are production-oriented examples, not a
claim that a Dockerfile alone makes an application enterprise-ready.

## Project completion standard

हर project में:

1. `docker compose config` या build command से configuration validate करें.
2. App चलाकर expected endpoint/behavior verify करें.
3. Container logs, health, mounts, network और image inspect करें.
4. Failure case का परीक्षण करें (उदाहरण: app बंद, गलत port, service restart).
5. Secret/image/port exposure की समीक्षा करें.
6. Cleanup से पहले persistent data का प्रभाव समझें और अपना lab साफ करें.

### आगे का capstone

कम-से-कम तीन अलग project patterns पूरा करें—एक multi-stage build, एक
multi-service Compose stack, और एक restricted batch/observability workload।
अपने application को CI में test/build/scan करें और release artifact को digest
से पहचानें। Production deployment से पहले rollback, monitoring, data recovery,
secret handling और access-control plan भी test करें.

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
