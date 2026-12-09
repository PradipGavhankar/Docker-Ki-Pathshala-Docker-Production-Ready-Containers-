# 12 — Production and orchestration

> **Simple words:** Production वह जगह है जहाँ असली users आपका app इस्तेमाल करते
> हैं। वहाँ पहुँचने से पहले सुरक्षा, data backup, health और वापस पुराने version
> पर जाने का तरीका जाँचना जरूरी है.

**Professional English:** Production readiness depends on the complete service
and operating model: artifact integrity, runtime controls, data recovery,
networking, observability, upgrades, and a tested rollback—not merely starting
a container.

Production deployment केवल `docker run` command नहीं है। Image lifecycle,
security, health, persistence, backup, networking, upgrades, scaling, monitoring
और incident response का design चाहिए.

## Production readiness review

- **Artifact:** Reviewed base image, reproducible build, version/digest, SBOM,
  vulnerability remediation and rollback plan.
- **Runtime:** Non-root user, minimal privileges, explicit configuration,
  resource limits, health check, graceful shutdown.
- **Data:** Externalized persistent data, backup/restore test, migration and
  retention strategy.
- **Network:** Only required ports published, service segmentation, TLS at the
  appropriate boundary.
- **Operations:** Centralized logs/metrics, alerting, update cadence, ownership,
  runbook and tested recovery.
- **Supply chain:** Trusted CI, protected releases, limited credentials and
  verified deployment artifact.

## Orchestration decision

- **Docker Compose:** Strong option for local development and a defined
  single-host app lifecycle; assess availability and operations needs before
  production use.
- **Docker Swarm mode:** Docker Engine's built-in clustering/orchestration
  features, including services and overlay networking. Evaluate current
  maintenance/support and operational fit for your organization.
- **Kubernetes:** A separate container orchestration platform with its own API,
  scheduler and operational ecosystem. Docker-built OCI images can run there;
  Kubernetes does not require Docker Engine on every node.

Pick a platform based on availability, scale, team expertise, security,
ecosystem and operational support—not because a tool is fashionable.

## Lab review

Use the Project 02 Compose app and write a one-page release checklist:
deployment image identity, data survival, exposed ports, health signal,
resource policy, backup/restore test and rollback procedure. Do not deploy the
example publicly.

### अपनी समझ जाँचें

1. Docker Compose, Swarm और Kubernetes में से चुनते समय किन operational needs
   को देखना चाहिए?
2. Image digest rollback में कैसे मदद करता है?
3. Backup मौजूद होना और restore test होना एक ही बात क्यों नहीं है?

### Official reading

- [Docker Engine](https://docs.docker.com/engine/)
- [Swarm mode overview](https://docs.docker.com/engine/swarm/)
- [Kubernetes concepts](https://kubernetes.io/docs/concepts/)
- [Docker Hardened Images](https://docs.docker.com/dhi/)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
