# Docker Ki Pathshala — Zero se Production tak

Docker सीखें concept-by-concept, hands-on labs और real-world projects के साथ.
यह roadmap beginners से लेकर production teams तक के लिए है और Hindi + English
में लिखा गया है.

Docker बिल्कुल नया है? कोई बात नहीं—पहले [Introduction](./00-Introduction-परिचय/README.md)
पढ़ें, एक बार में एक छोटा कदम लें, और examples को copy-paste करने के बाद उनका
मतलब भी समझें। Docker install करने या shared computer पर commands चलाने से पहले
teacher/parent की मदद लें.

> **Learning rule:** पहले concept समझें, फिर command चलाएँ, परिणाम verify करें,
> और अंत में cleanup करें। Production में इस्तेमाल से पहले हर example को अपनी
> security, availability और compliance requirements के अनुसार review करें।

## आसान तरीका

1. **देखें:** [Snaps diagrams](./Snaps/README.md) से picture समझें.
2. **पढ़ें:** हर topic के “Simple words” हिस्से से शुरुआत करें.
3. **करें:** पहले छोटे local lab को चलाएँ; फिर project बनाएं.
4. **जाँचें:** command का output देखें और पूछें “यह हुआ क्यों?”
5. **साफ करें:** cleanup instructions पढ़ें—volume हटाने से saved data मिट सकता है.

![Source code से image और running container तक Docker learning path](./Snaps/docker-learning-path.svg)

## Learning path

| क्रम | विषय | क्या सीखेंगे |
|---|---|---|
| 00 | [Introduction](./00-Introduction-परिचय/README.md) | Roadmap, prerequisites और Docker का सही mental model |
| 01 | [Setup and prerequisites](./01-Setup-Prerequisites/README.md) | Docker Desktop / Engine, CLI और सुरक्षित lab setup |
| 02 | [Container fundamentals](./02-Container-Fundamentals/README.md) | Images, containers, isolation, namespaces और cgroups |
| 03 | [CLI, images and containers](./03-Docker-CLI-Images-Containers/README.md) | Lifecycle commands, tags, inspect, logs और cleanup |
| 04 | [Dockerfile and image builds](./04-Dockerfile-Image-Building/README.md) | Layers, BuildKit, cache, multi-stage और multi-platform builds |
| 05 | [Storage and persistence](./05-Storage-Volumes/README.md) | Writable layers, volumes, bind mounts और tmpfs |
| 06 | [Container networking](./06-Docker-Networking/README.md) | Bridge networks, DNS, ports और network isolation |
| 07 | [Docker Compose](./07-Docker-Compose/README.md) | Multi-container application lifecycle and configuration |
| 08 | [Registries and distribution](./08-Registries-Publishing/README.md) | Docker Hub/private registries, tags, digests and attestations |
| 09 | [Container security](./09-Docker-Security/README.md) | Least privilege, secrets, image scanning and daemon safety |
| 10 | [Operations and troubleshooting](./10-Operations-Troubleshooting/README.md) | Health, logs, resource limits, debugging and cleanup |
| 11 | [CI/CD](./11-CI-CD-with-GitHub-Actions/README.md) | Automated test, build, scan and publish workflow |
| 12 | [Production and orchestration](./12-Production-Orchestration/README.md) | Deployment decisions, Docker Swarm and Kubernetes boundaries |
| 13 | [Hands-on projects](./13-Docker-Projects/README.md) | Ten Dockerfile projects covering APIs, builds, storage, networks and observability |
| 14 | [Docker production playbook](./14-Docker-Production-Playbook/README.md) | Hindi-first end-to-end lesson, production workflow and interview practice |
| 15 | [Docker interview questions and answers](./15-Docker-Interview-Questions-and-Answers/README.md) | Fundamentals to expert-level theory and production scenarios |

### Suggested sequence

1. Complete modules 00–03 and run every command in a disposable local lab.
2. Build the examples in modules 04–07; inspect the resulting image, network,
   mounts and health status.
3. Complete modules 08–12 before publishing or deploying anything.
4. Finish the projects in order and write down the decisions, verification steps
   and cleanup performed.
5. Use module 15 to revise concepts and practice explaining your decisions in
   interview-style scenarios.

## Category-wise concept map

| Category | Concepts covered | Modules |
|---|---|---|
| Foundations and architecture | Docker Desktop/Engine, client and daemon, images, containers, OCI, namespaces, cgroups, isolation boundaries | 00–02 |
| CLI and runtime | Resource lifecycle, commands, tags/digests, inspection, logs, Docker contexts and Engine API | 03 |
| Image engineering | Dockerfile instructions, build context, `.dockerignore`, layers/cache, BuildKit, multi-stage and multi-platform builds, build secrets | 04 |
| Storage and persistence | Writable layers, named/anonymous volumes, bind mounts, tmpfs, data lifecycle and cleanup | 05 |
| Networking | Bridge, host, none and overlay networks, service DNS, port publishing and exposure boundaries | 06 |
| Application composition | Compose services, configuration, profiles, dependencies, health checks, secrets, networks, volumes and lifecycle | 07 |
| Distribution and supply chain | Registries, authentication, tags/digests, SBOM, provenance and build attestations | 08, 11 |
| Container security | Least privilege, non-root users, capabilities, rootless mode, daemon access, secrets and image scanning | 09 |
| Operations and reliability | Logs, events, health, resource constraints, troubleshooting, backup/restore and rollback | 10, 12 |
| Delivery and platform choices | CI/CD, release controls, Compose, Swarm, Kubernetes boundaries, operational readiness | 11–12 |
| Practice and interview readiness | Guided builds, multi-service design, secure delivery, production review, theory and scenario answers | 13–15 |

Kubernetes is a separate orchestration platform; Docker images use standard OCI
formats and can be used by Kubernetes, but Docker Engine is not Kubernetes.
This curriculum covers the major Docker concepts in these categories; Docker
adds and changes product features over time, so use the linked official
documentation for current behavior and less-common options.

## Reference policy

Commands and concepts are based on authoritative documentation linked in each
module and in the final interview guide. Documentation and supported image
versions change over time. Check current compatibility and release notes before
adopting a version in a real environment. Examples are for learning, not a
production security certification.

## Contribution guide

Keep examples reproducible, local-first and free of real credentials. Pin
dependencies for production examples, explain cleanup, and link to authoritative
vendor documentation when behavior is version-sensitive.

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
