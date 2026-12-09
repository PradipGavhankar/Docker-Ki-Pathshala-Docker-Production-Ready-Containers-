# Docker Production Playbook

> **यह किसके लिए है?** Docker सीखने वाले beginners से लेकर production teams तक।
> पहले आसान हिन्दी पढ़ें, फिर commands अपने local lab में चलाएँ। कोई command
> समझ न आए तो उसे shared या production computer पर न चलाएँ.

**Topic:** Docker containers — app को image में pack करना, सुरक्षित तरीके से
चलाना, और team तक पहुँचाना.

## 1. पहले हिन्दी में आसान समझ

मान लो तुम्हारे पास एक खिलौने की recipe है:

- **Dockerfile** recipe है.
- **Image** recipe से बना बंद खिलौना-box है—app चलाने की files इसमें होती हैं.
- **Container** उस box से निकला खिलौना है जो अभी चल रहा है.
- **Registry** boxes रखने और बाँटने वाली library है.
- **Volume** app का जरूरी data रखने वाली अलग तिजोरी है.

Docker app को एक जैसी तरह से अलग-अलग computers पर चलाने में मदद करता है।
Container एक अलग डिब्बे जैसा है, लेकिन वह computer का operating system कुछ
हिस्सों में साझा करता है—इसलिए इसे पूरी तरह अलग virtual computer न समझें.

### क्यों चाहिए और अंदर क्या होता है?

“मेरे computer पर चलता है, तुम्हारे पर नहीं” वाली परेशानी कम करने के लिए app की
files और runtime को image में pack करते हैं। Docker Engine image से container
बनाता है; container को network और storage दिया जा सकता है। Container हटाने पर
उसकी अपनी writable layer मिट सकती है, इसलिए बचाने वाला data volume में रखें.

याद रखने की trick: **Recipe → Box → Running app → Library**.

## 2. English explanation

Docker is a platform for building, distributing, and running containerized
applications. A Dockerfile describes a build; BuildKit turns the build context
and instructions into an image. The Docker Engine creates a container from that
image with runtime configuration such as its command, network, mounts, and
resource limits. A registry stores and distributes images.

Use containers to package applications consistently and to improve development,
testing, and release workflows. Do not treat a container as a virtual machine,
a complete security boundary, a backup system, or a deployment strategy by
itself. Containers share the host kernel; the daemon and its socket are
privileged resources.

### Workflow and key settings

```text
Dockerfile + source → build → image → scan/test → registry → run/deploy
                                                ↓
                                       logs / health / feedback
```

| Setting | Meaning |
|---|---|
| `FROM` | Starting image/build stage |
| `COPY` | Files copied from build context |
| `WORKDIR` | Working directory for later build/runtime instructions |
| `USER` | Default process identity |
| `CMD` / `ENTRYPOINT` | Default process and arguments |
| `EXPOSE` | Image metadata describing an intended port; it does not publish it |
| `-p HOST:CONTAINER` | Publish a container port through a host port |
| `--mount` / Compose `volumes` | Attach persistent or host-managed data |
| `--memory`, `--cpus` | Bound container resource use |

Use Docker locally, in CI and for packaging an application. Choose Compose,
Swarm, Kubernetes or another deployment platform based on availability,
operational needs and team skill—not because one tool is automatically
production-ready.

## 3. Simple working example

This repository includes a complete runnable static-site example:

```text
13-Docker-Projects/01-static-site/
├── Dockerfile
├── .dockerignore
├── README.md
└── site/
    └── index.html
```

Its Dockerfile is intentionally small:

```dockerfile
FROM nginx:alpine

COPY site/ /usr/share/nginx/html/
```

`FROM` chooses a base image. `COPY` puts the site files into the Nginx web root.
The host port is chosen when the container starts, not in this Dockerfile.

Run from the project directory:

```sh
cd 13-Docker-Projects/01-static-site
docker build --tag pathshala-site:dev .
docker run --rm --name pathshala-site \
  -p 127.0.0.1:8080:80 pathshala-site:dev
```

Open `http://127.0.0.1:8080` in a browser. Stop with `Ctrl+C`; `--rm` removes
the container. The image remains.

**Expected result:** the page title is “Docker Ki Pathshala” and the page says
“My first static site running in a Docker container.” Build output varies by
Docker version, platform, network and cache; do not expect identical layer
messages.

## 4. Production-style example

The runnable [persistent counter API](../13-Docker-Projects/02-persistent-counter-api/README.md)
demonstrates safer defaults in a small local example:

```text
app source → Dockerfile (non-root user) → image
                                         ↓
                       Compose: loopback port + healthcheck
                               + named data volume
```

It uses a non-root app user, a read-only root filesystem, a named volume for
data, a loopback-only published port, dropped Linux capabilities and a health
check. Start and verify it:

```sh
cd 13-Docker-Projects/02-persistent-counter-api
docker compose config
docker compose up --build --detach
docker compose ps
curl --fail http://127.0.0.1:8080/healthz
curl --fail http://127.0.0.1:8080/
docker compose logs
```

Expected health response:

```json
{"status": "ok"}
```

This is a **teaching example, not a production-ready web service**: it has no
authentication, rate limiting, robust concurrent database, backup system,
centralized telemetry, or high availability. Use a managed/production database
and your organization’s security and operations standards for a real service.
Never put credentials in the Dockerfile, Compose file, source code, or Git.

### Good production practices

1. **Run with minimum privilege.** Use a non-root user, drop unnecessary
   capabilities, avoid privileged mode and mount only required paths.
   **Bad:** run every app as root with `--privileged`.
   **Good:** make the app own its data directory and grant only required access.
2. **Make releases traceable.** Test and scan the image, publish a versioned
   release, record its immutable digest, and deploy that reviewed artifact.
   **Bad:** deploy whatever `latest` points to today.
   **Good:** use a reviewed release reference and retain a rollback artifact.
3. **Keep data and secrets out of the image.** Store durable data in an
   appropriate volume/service; inject secrets at runtime from an approved
   secret manager.
   **Bad:** `COPY . .` with `.env` and passwords.
   **Good:** use `.dockerignore` and a runtime secret integration.
4. **Observe and limit.** Set suitable CPU/memory constraints, health probes,
   log collection, alerts and a graceful shutdown/rollback plan.
   **Bad:** assume “container is running” means “users can use the app”.
   **Good:** test a meaningful readiness signal and monitor errors and latency.

### Bad production practices — danger zone 🚨

| Bad practice | Risk | Safer correction |
|---|---|---|
| Hard-code a password in Dockerfile or `ENV` | It can leak through source, build history or image inspection | Use a runtime secret manager; rotate any exposed secret |
| Publish every port to every interface | Unintended public access and attack surface | Publish only required ports; restrict host/network exposure |
| Run root/`--privileged` by default | A compromise can gain broader host access | Non-root identity, minimum capabilities, avoid privileged mode |
| Use mutable `latest` as release identity | Different machines can run different image contents | Version and record the approved image digest |
| Store important data only in the container layer | Recreating/removing a container can lose data | Use a managed data service or persistent volume with backup/restore |
| Give an app access to `/var/run/docker.sock` | Docker API access can control the host daemon | Do not mount the socket unless a reviewed, tightly scoped design requires it |
| Skip tests, image scan, limits and monitoring | Failures and resource exhaustion may go unnoticed | Add CI checks, runtime limits, telemetry and incident ownership |

🚨 **DO NOT USE IN PRODUCTION:** real secrets in image/build args, public
unauthenticated Docker daemon access, unnecessary `--privileged`, or data
without a tested recovery plan.

## 5. Production mindset checklist

Before release, ask:

```text
✅ Is the base image supported, reviewed and updated?
✅ Are build inputs controlled and unnecessary files excluded?
✅ Does the app run as non-root with only required permissions?
✅ Are secrets external to source, image, logs and build arguments?
✅ Are only necessary ports and mounts exposed?
✅ Are CPU/memory limits, health checks and graceful shutdown configured?
✅ Are logs/metrics collected and alerts owned by a team?
✅ Are persistent data backups and restore tests in place?
✅ Did tests and image security checks pass?
✅ Is the deployed image identified by a release/digest?
✅ Is there an approval, rollback and incident plan?
✅ Were the expected cost and resource use reviewed?
```

## 6. DevOps jokes 😂

> Developer: “मेरे laptop पर तो चल रहा था!”  
> DevOps: “ठीक है, अब इसे image में pack करके test भी करते हैं।” 😄

> Container: “मैंने तो data save किया था!”  
> Engineer: “कहाँ?”  
> Container: “मेरी writable layer में…”  
> Engineer: “इसीलिए volume बनाते हैं!” 😂

## 7. Example response shape (illustrative)

The health endpoint in the counter API returns a JSON object with a status
field. This is an illustrative response shape, not captured terminal output:

```text
{"status": "ok"}
```

When you run the command, inspect the response from your own environment. A
successful response confirms the health route answered at that moment; it does
not prove database durability, security, availability, or production readiness.
Compose output varies with versions and startup timing.

## 8. Real-world architecture

```text
Developer
   ↓ code + review
Git repository → CI tests → build image → security checks / SBOM
                                            ↓ approved release
                                     private registry
                                            ↓ digest
                                deployment platform
                                            ↓
                         health + logs + metrics + alerts
                                            ↓
                                 feedback / rollback
```

- **Git and review:** change history and human review.
- **CI:** repeatable tests and build, with limited credentials.
- **Registry:** private or approved artifact distribution.
- **Deployment:** runs the reviewed image with its runtime configuration.
- **Monitoring:** tells the team whether the service is healthy for users.
- **Feedback:** incidents, cost and usage inform the next change.

## 9. Security angle

- Treat access to the Docker daemon/socket as powerful administrator access.
- Do not expose an unauthenticated daemon API on a network.
- Keep credentials out of Git, image layers, build arguments and logs.
- Use trusted, maintained images; scan and update them regularly.
- Use non-root processes, minimal capabilities, restricted mounts and network
  exposure.
- Protect registry write access and CI identity; prefer short-lived credentials
  or OIDC where supported.
- Keep sensitive runtime values in an approved secrets manager. Compose secrets
  help provide secrets to services but do not replace organization-wide secret
  lifecycle management.
- Rootless mode may reduce some risks but does not remove every risk or replace
  patching and least privilege.

## 10. FinOps / cost angle

Docker does not make compute, storage, network egress or registry retention
free. Cost generally comes from the machine/cluster running containers, their
allocated resources, persistent storage, network traffic, logging/monitoring,
and artifact storage.

- Set CPU and memory requests/limits appropriate to measured workload.
- Remove abandoned lab containers/images and old registry artifacts under a
  reviewed retention policy.
- Right-size hosts; monitor utilization before scaling.
- Avoid endless high-volume debug logs; set retention and sampling policies.
- Track environment/owner/service labels where the platform supports cost
  allocation. Use cloud budgets/alerts for the actual compute platform.
- Keep backups, availability and security requirements in the cost estimate;
  cheapest is not always least expensive to operate.

## 11. DevOps lifecycle connection

```text
Plan → Code → Git/PR → Test → Build image → Scan
  → Publish → Deploy → Monitor → Feedback
```

Docker is central to the **build/package** step and commonly appears in test,
publish and deploy stages. Docker alone does not provide code review, release
approval, service monitoring, backups or a full deployment platform.

## 12. Interview preparation

अधिक विस्तृत beginner-to-expert theory और scenario-based answers के लिए अंतिम
[Docker interview guide](../15-Docker-Interview-Questions-and-Answers/README.md)
देखें.

### Beginner

1. **What is a Docker image?**  
   A read-only template used to create containers; it contains filesystem layers
   and image configuration.
2. **What is a container?**  
   A running or stopped instance created from an image with runtime settings.
3. **Image vs container?**  
   Image is the packaged template; container is the instance using that
   template.
4. **Does `EXPOSE 80` publish port 80 on the host?**  
   No. It documents intended container port metadata; publishing is configured
   at runtime or in Compose.
5. **How do you see a container’s logs?**  
   Use `docker logs CONTAINER` or `docker compose logs SERVICE`.

### Intermediate

1. **What is a Dockerfile layer?**  
   Build instructions create image layers; cache reuse depends on instruction
   and input changes.
2. **What is a multi-stage build?**  
   Multiple `FROM` stages let build tools stay out of the final runtime image.
3. **Volume vs bind mount?**  
   Docker manages volume lifecycle; a bind mount maps a specific host path.
4. **How do containers find each other in Compose?**  
   Services on a shared Compose network can use service DNS names and
   container ports.
5. **Why use a health check?**  
   It reports an app-level health signal; a running process alone does not
   guarantee a ready service.

### Production / scenario-based

1. **A container runs as root. What would you review?**  
   Whether root is needed, app file ownership, non-root support, capabilities,
   mounts and host/daemon permissions. Prefer least privilege.
2. **A secret was copied into an image. What now?**  
   Treat it as exposed: rotate/revoke it, remove it from source and rebuild.
   Removing a visible layer alone does not revoke the credential.
3. **The service is healthy but users cannot connect. What do you check?**  
   App listener, published host address/port, firewall, routing, proxy and
   whether health checks the same user path.
4. **Data disappeared after deployment. How do you prevent recurrence?**  
   Identify the mount and lifecycle, restore from backup if available, move
   durable data to managed persistent storage, and test restore/recreation.
5. **How do you roll back a bad container release?**  
   Redeploy the previously approved immutable digest, validate health and
   compatibility, then investigate. Plan schema/data migrations for backward
   compatibility.

## 13. Hands-on assignment

> **अब तुम खुद यह implementation करो।**

Start with the included static-site project:

```text
13-Docker-Projects/01-static-site/
├── Dockerfile
├── .dockerignore
└── site/index.html
```

1. Change the page text and build the image.
2. Start it on `127.0.0.1:8080`, open it in a browser, and read its logs.
3. Stop and remove the container; verify the image still exists.
4. Inspect the image history and explain each build instruction.
5. Try a second host port. Explain which address the service listens on.
6. Add a harmless file that should not enter the build context and exclude it
   with `.dockerignore`.

**Expected result:** the browser shows your updated page; `docker ps` shows the
running container before stop and no such container after cleanup.

**Production improvements:** review and pin the base image; use a release
pipeline, vulnerability policy and digest; add appropriate access controls,
monitoring and a rollback plan. Do not publish this sample as a public service
without a security review.

## 14. Common confusions

| Confusion | सही समझ |
|---|---|
| Image और container एक चीज हैं | Image template है; container उससे बना instance है |
| `EXPOSE` से port public हो जाता है | Host port publish अलग runtime setting है |
| Container हटेगा तो volume भी हटेगा | Named volumes सामान्यतः अलग रहते हैं; explicit volume cleanup data मिटा सकता है |
| `running` मतलब app ठीक है | Process चल सकता है, जबकि app requests fail कर रहा हो |
| Docker container एक छोटी VM है | Container host kernel साझा करता है |
| `latest` हमेशा सबसे नया/सुरक्षित है | यह mutable tag है; release identity के लिए version/digest देखो |
| Dockerfile `ENV` secret सुरक्षित रखता है | Image config/layers inspect हो सकते हैं; secrets वहाँ न रखें |

## 15. Important comparison

| Feature | Container | Virtual machine |
|---|---|---|
| Kernel | Host kernel साझा करता है | अपना guest OS/kernel |
| Startup/resource use | सामान्यतः हल्का/तेज | सामान्यतः अधिक resources |
| Isolation model | OS-level isolation | Hypervisor और guest OS |
| Best fit | App packaging and process isolation | अलग OS/kernel या VM boundary की जरूरत |
| Security note | अकेले पूर्ण security boundary न मानें | इसे भी patching/hardening चाहिए |

| Feature | Image | Container |
|---|---|---|
| Role | Packaged template | Image से बना runtime instance |
| Writable state | Image layers read-only | Container की writable layer हो सकती है |
| Persistence | Artifact के रूप में रहता है | Remove करने पर container layer हटती है |

## 16. Ten golden rules

1. Image बनाओ, फिर चलाओ.
2. Container को VM मत समझो.
3. Secrets को Git या image में मत रखो.
4. App को non-root चलाओ जहाँ संभव हो.
5. केवल जरूरी ports publish करो.
6. बचाने वाला data volume/managed storage में रखो.
7. Release image को traceable version/digest दो.
8. Tests और security checks के बिना release मत करो.
9. Logs, health, resources और backups monitor/test करो.
10. Production में deploy से पहले review और rollback सोचो.

## 17. Version and source notes

Docker documentation and product capabilities evolve. Verify the current
supported Engine/Compose versions, base-image tags, registry policies and
platform behavior before production use. These examples are local learning
materials, not a certification or security guarantee.

- [Docker Engine security](https://docs.docker.com/engine/security/)
- [Docker Build](https://docs.docker.com/build/)
- [Docker Compose](https://docs.docker.com/compose/)
- [Docker storage](https://docs.docker.com/engine/storage/)
- [Docker networking](https://docs.docker.com/engine/network/)
- [Docker Scout](https://docs.docker.com/scout/)
- [Docker rootless mode](https://docs.docker.com/engine/security/rootless/)

## Interview closing line

> “I use Docker to produce traceable, tested application images and run them
> with least privilege, explicit networking and persistent storage where
> needed. I pair containers with CI, image scanning, monitoring, backups and a
> tested rollback plan rather than treating Docker as the whole production
> platform.”


### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
