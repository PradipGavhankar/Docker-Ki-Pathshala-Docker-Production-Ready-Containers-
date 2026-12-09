# 15 — Docker interview questions and answers

यह module Docker fundamentals से लेकर production architecture और troubleshooting
तक interview preparation देता है। हर answer पहले सरल हिन्दी में है, फिर
professional English में। Scenario answers एक सुरक्षित जांच-क्रम बताते हैं;
पहले evidence इकट्ठा करें, फिर बदलाव करें.

> **Scope:** Docker और containers का यह curated study guide है, Docker की हर
> product feature का exhaustive reference नहीं। Commands और capabilities
> release, operating system और environment के अनुसार बदल सकती हैं—official
> documentation को current source of truth मानें.

## विषयों का मानचित्र

| विषय | सीखने के modules |
|---|---|
| Foundations, Engine, images और isolation | [00](../00-Introduction-परिचय/README.md), [01](../01-Setup-Prerequisites/README.md), [02](../02-Container-Fundamentals/README.md), [03](../03-Docker-CLI-Images-Containers/README.md) |
| Dockerfile, BuildKit और image supply chain | [04](../04-Dockerfile-Image-Building/README.md), [08](../08-Registries-Publishing/README.md) |
| Storage, networking और Compose | [05](../05-Storage-Volumes/README.md), [06](../06-Docker-Networking/README.md), [07](../07-Docker-Compose/README.md) |
| Security, CI/CD और operations | [09](../09-Docker-Security/README.md), [10](../10-Operations-Troubleshooting/README.md), [11](../11-CI-CD-with-GitHub-Actions/README.md) |
| Production, orchestration और projects | [12](../12-Production-Orchestration/README.md), [13](../13-Docker-Projects/README.md), [14](../14-Docker-Production-Playbook/README.md) |

## 1. Foundations and architecture

### 1. Docker क्या है और यह कौन-सी समस्या हल करता है?

**उत्तर (सरल हिन्दी):** Docker app और उसकी जरूरतों को image में pack करके अलग-अलग machines पर दोहराने योग्य तरीके से चलाने में मदद करता है.

**Answer (professional English):** Docker provides tools to build, distribute, and run containerized applications. It improves consistency, but does not by itself provide orchestration, backups, monitoring, or a complete security boundary.

### 2. Docker Engine के मुख्य हिस्से कौन-से हैं?

**उत्तर (सरल हिन्दी):** CLI command भेजता है, daemon उसे समझकर images, containers, networks और volumes manage करता है.

**Answer (professional English):** Docker Engine follows a client-server model: the CLI or another client communicates through the Engine API with the `dockerd` daemon, which manages Docker objects and delegates container lifecycle work to lower-level components.

### 3. Image और container में क्या अंतर है?

**उत्तर (सरल हिन्दी):** Image read-only packed template है; container उस image से runtime settings के साथ बना instance है.

**Answer (professional English):** An image is a layered artifact with configuration; a container is an isolated process and its runtime state, including a writable layer, created from that image.

### 4. Container और virtual machine में मुख्य अंतर क्या है?

**उत्तर (सरल हिन्दी):** Container host का kernel साझा करता है; VM अपना guest operating system और kernel चला सकती है.

**Answer (professional English):** Containers use operating-system-level isolation and share a host kernel. Virtual machines virtualize hardware and run a guest OS; the isolation and operational trade-offs differ, and neither removes the need for security controls.

### 5. OCI का Docker से क्या संबंध है?

**उत्तर (सरल हिन्दी):** OCI खुले standards बनाता है, ताकि container images और runtimes अलग tools के बीच काम कर सकें.

**Answer (professional English):** The Open Container Initiative defines specifications such as the image format and runtime bundle. Docker tooling supports OCI-compatible artifacts, but an OCI format does not make every runtime feature identical.

### 6. Docker Desktop, Docker Engine, containerd और `runc` को कैसे अलग समझेंगे?

**उत्तर (सरल हिन्दी):** Docker Engine daemon और API देता है; Desktop macOS/Windows सहित development environments में Docker अनुभव और Linux VM integration देता है. containerd और `runc` lower-level lifecycle/runtime काम में भाग लेते हैं.

**Answer (professional English):** Docker Desktop packages a developer-facing environment, while Docker Engine is the daemon/API technology. `containerd` manages container lifecycle tasks and an OCI runtime such as `runc` creates the container process; exact packaging depends on the platform and release.

### 7. Namespaces और cgroups क्या करते हैं?

**उत्तर (सरल हिन्दी):** Namespaces process को अलग-अलग system views देते हैं; cgroups resource usage को measure और limit करने में मदद करते हैं.

**Answer (professional English):** Linux namespaces isolate views such as process IDs, mounts, and networking; control groups account for and constrain resources. They are complementary kernel mechanisms, not a complete VM-equivalent boundary.

### 8. Docker CLI/API और daemon की security क्यों महत्वपूर्ण है?

**उत्तर (सरल हिन्दी):** Daemon को host पर powerful काम करने का अधिकार हो सकता है, इसलिए उसकी socket/API access केवल trusted identities तक सीमित रखें.

**Answer (professional English):** Access to a privileged daemon can enable host-level effects through container and mount operations. Protect the socket and remote endpoints with strong access controls; never expose an unauthenticated daemon API.

## 2. Images and image building

### 9. Image layers और container writable layer क्या हैं?

**उत्तर (सरल हिन्दी):** Image कई read-only filesystem layers से बन सकती है; container अपनी अलग writable layer जोड़ता है.

**Answer (professional English):** Image layers are reusable filesystem changes represented in the image. A container adds runtime state and a writable layer; removing that container removes its writable-layer data unless it was stored in a separate mount.

### 10. Build context और `.dockerignore` क्यों जरूरी हैं?

**उत्तर (सरल हिन्दी):** Build context वे files हैं जो builder को भेजी जाती हैं; `.dockerignore` अनावश्यक files और accidental secrets को बाहर रखता है.

**Answer (professional English):** The build context is the input set available to a build. A carefully maintained `.dockerignore` reduces transfer and cache noise and helps prevent unintended files from entering the build, but it is not a substitute for secret management.

### 11. `RUN`, `CMD` और `ENTRYPOINT` में क्या अंतर है?

**उत्तर (सरल हिन्दी):** `RUN` image build के समय चलता है; `CMD` default command/arguments देता है; `ENTRYPOINT` container का मुख्य executable तय करता है.

**Answer (professional English):** `RUN` executes during image construction. `CMD` supplies defaults that can be overridden at runtime, while `ENTRYPOINT` defines the executable; their interaction depends on shell versus exec form and runtime arguments.

### 12. Dockerfile में exec form क्यों उपयोगी है?

**उत्तर (सरल हिन्दी):** Exec form app को सीधे main process बना सकती है, जिससे signals और shutdown behavior अधिक स्पष्ट रहते हैं.

**Answer (professional English):** JSON/exec form avoids an extra shell process and generally makes signal delivery and argument handling clearer. The application still needs to handle termination gracefully; use an init process when child-process reaping is required.

### 13. Build cache क्या है और cache invalidation कैसे सोचेंगे?

**उत्तर (सरल हिन्दी):** समान build inputs और steps दोबारा आने पर cache काम बचा सकता है; बदले हुए inputs से उस step और आगे के steps फिर चल सकते हैं.

**Answer (professional English):** BuildKit can reuse eligible cached results based on the instruction and its inputs. Order stable dependency inputs before frequently changing source where appropriate, and never rely on cache as a security or freshness guarantee.

### 14. Multi-stage build का उद्देश्य क्या है?

**उत्तर (सरल हिन्दी):** Build और test tools एक stage में रखें और final image में सिर्फ चलाने के लिए जरूरी artifacts copy करें.

**Answer (professional English):** Multi-stage builds separate build-time dependencies from the final runtime stage, which can reduce attack surface and image size. Verify that required runtime libraries, certificates, and assets are still present.

### 15. `ARG` और `ENV` secrets रखने के सुरक्षित तरीके क्यों नहीं हैं?

**उत्तर (सरल हिन्दी):** ये values build history, metadata या image में दिख सकती हैं; secrets के लिए dedicated secret mechanism इस्तेमाल करें.

**Answer (professional English):** Build arguments and environment variables are not secret stores and may be exposed through image metadata, build records, or runtime inspection. Use BuildKit secret mounts for build-time credentials and a suitable runtime secret manager for application secrets.

### 16. Multi-platform image कैसे चुनती है कि कौन-सा variant चलाना है?

**उत्तर (सरल हिन्दी):** Registry में multi-platform image index अलग architecture के manifests बताता है; pull करने वाला client host platform के अनुकूल variant चुनता है.

**Answer (professional English):** A multi-platform image reference can resolve through an image index/manifest list to a platform-specific manifest. Builds may use native builders, emulation, or cross-compilation; test architecture-specific dependencies and behavior.

### 17. SBOM और provenance/attestation में क्या अंतर है?

**उत्तर (सरल हिन्दी):** SBOM image में शामिल components की सूची है; provenance बताती है कि artifact किस source और build process से बना.

**Answer (professional English):** An SBOM describes software components, while provenance records claims about how an artifact was produced. They improve visibility and verification but require trustworthy generation, storage, and policy checks.

## 3. Container lifecycle and runtime

### 18. `docker run`, `create`, `start`, `stop` और `rm` में क्या संबंध है?

**उत्तर (सरल हिन्दी):** `run` सामान्यतः container बनाकर शुरू करता है; `create` केवल बनाता है, `start` चलाता है, `stop` रोकता है और `rm` हटाता है.

**Answer (professional English):** These commands represent distinct lifecycle operations. A stopped container can retain configuration and writable-layer state until removed; an image is a separate resource.

### 19. Container start होते ही क्यों exit कर सकता है?

**उत्तर (सरल हिन्दी):** Container का मुख्य process खत्म होते ही container रुक सकता है; command, configuration और logs जांचें.

**Answer (professional English):** A container runs its configured main process; it is not a general-purpose VM expected to stay alive without a foreground process. Inspect exit status, entrypoint/command, configuration, and application logs.

### 20. `docker exec` और नया container चलाने में क्या अंतर है?

**उत्तर (सरल हिन्दी):** `exec` चलते container में अतिरिक्त process चलाता है; नया `run` image से अलग container बनाता है.

**Answer (professional English):** `docker exec` starts a process in an existing running container and is useful for inspection or debugging. Changes made interactively are usually not a reproducible deployment method; update source/build configuration instead.

### 21. PID 1 और graceful shutdown क्यों मायने रखते हैं?

**उत्तर (सरल हिन्दी):** Container का main process termination signal को समझकर जरूरी काम पूरा करे और सही तरह बंद हो.

**Answer (professional English):** The container's main process receives lifecycle signals and determines whether shutdown is graceful. Ensure the application handles the configured stop signal and timeout; an init process can help manage child processes where needed.

### 22. `running` status और healthy service एक ही बात क्यों नहीं हैं?

**उत्तर (सरल हिन्दी):** Process चल सकता है, लेकिन app request का जवाब न दे; health check app की उपयोगी जांच होनी चाहिए.

**Answer (professional English):** Runtime state only reports process lifecycle. A health check can add an application-level signal, but it must match the service's readiness needs and does not replace end-to-end monitoring.

### 23. CPU और memory limits क्यों तय करें?

**उत्तर (सरल हिन्दी):** Limits एक container को host के सारे resources इस्तेमाल करने से रोकने और capacity plan करने में मदद कर सकती हैं.

**Answer (professional English):** Resource constraints help bound consumption and reduce noisy-neighbor impact. Set them from measured workload behavior and platform support; overly tight limits can cause throttling, failures, or OOM kills.

### 24. Restart policy क्या करती है और क्या नहीं करती?

**उत्तर (सरल हिन्दी):** Restart policy process के exit पर फिर start करने का व्यवहार तय करती है; यह खराब app या unhealthy dependency को ठीक नहीं करती.

**Answer (professional English):** Restart policies govern container restart behavior under defined exit conditions. They are not a substitute for readiness, retry logic, alerting, or an orchestrator's full reconciliation model.

## 4. Storage and networking

### 25. Volume, bind mount और tmpfs कब चुनेंगे?

**उत्तर (सरल हिन्दी):** Docker-managed persistent data के लिए volume, host path साझा करने के लिए bind mount, और अस्थायी memory-backed data के लिए tmpfs चुनें.

**Answer (professional English):** Choose a mount according to ownership, portability, persistence, performance, and host-access requirements. Review permissions and lifecycle before mounting sensitive paths.

### 26. Volume backup का विकल्प क्यों नहीं है?

**उत्तर (सरल हिन्दी):** Volume data को container से अलग रखता है, लेकिन गलती, disk failure या गलत cleanup से खुद नहीं बचाता.

**Answer (professional English):** A volume provides persistence relative to a container lifecycle, not backup, replication, or disaster recovery. Define and test backup, restore, retention, and recovery-point objectives separately.

### 27. Mount करने पर container की पुरानी files क्यों नहीं दिख सकतीं?

**उत्तर (सरल हिन्दी):** Mount destination पर मौजूद files को छिपा सकता है; पहले path और mount contents verify करें.

**Answer (professional English):** A mount overlays the target path in the container's filesystem view. Inspect mount source and destination before changing permissions or deleting data.

### 28. User-defined bridge network का default bridge से क्या लाभ है?

**उत्तर (सरल हिन्दी):** User-defined bridge पर जुड़े containers सामान्यतः नाम से खोजे जा सकते हैं और network membership स्पष्ट होती है.

**Answer (professional English):** User-defined bridge networks provide scoped connectivity and name-based discovery for attached containers. Avoid hard-coding ephemeral container IP addresses.

### 29. Port publish करना और container port पर listen करना अलग कैसे हैं?

**उत्तर (सरल हिन्दी):** App container के अंदर port पर listen करती है; `-p` host से उस container port तक रास्ता बनाता है.

**Answer (professional English):** A process must listen on the intended container interface and port. Port publishing configures host-to-container forwarding; bind address, host firewall, routing, and platform affect reachability.

### 30. Container-to-container traffic के लिए IP hard-code क्यों न करें?

**उत्तर (सरल हिन्दी):** Container IP बदल सकती है; shared user-defined network में service name/DNS इस्तेमाल करें.

**Answer (professional English):** Container addresses are dynamic implementation details. Use service discovery, such as Compose service names on a shared network, and configure the application to retry transient dependency failures.

### 31. Bridge, host, none, overlay, macvlan और ipvlan कब विचार करेंगे?

**उत्तर (सरल हिन्दी):** Driver चुनना single-host isolation, multi-host connectivity या physical-network integration की जरूरत पर निर्भर है.

**Answer (professional English):** Network drivers have different isolation, routing, address-management, and platform constraints. Prefer the simplest suitable network; validate host, firewall, switch, and IPAM requirements before using specialized drivers.

## 5. Compose, registries, and delivery

### 32. Docker Compose क्या करता है?

**उत्तर (सरल हिन्दी):** Compose YAML में services, networks, volumes और configuration बताकर multi-container app का lifecycle manage करता है.

**Answer (professional English):** Compose is an application model and CLI workflow for defining and managing services and related resources. A Compose file alone does not provide every production capability such as backups, high availability, or organization-wide secret management.

### 33. `depends_on` क्या service readiness की guarantee देता है?

**उत्तर (सरल हिन्दी):** यह startup ordering/conditions में मदद करता है, पर app को database ready होने तक retry करना भी चाहिए.

**Answer (professional English):** Dependency ordering is not equivalent to application-level resilience. Use health conditions where supported and implement bounded retries, timeouts, and clear failure behavior in the dependent service.

### 34. `docker compose down` और `down --volumes` में क्या अंतर है?

**उत्तर (सरल हिन्दी):** सामान्य `down` project containers/networks हटाता है; `--volumes` project volumes भी हटा सकता है, जिससे data मिट सकता है.

**Answer (professional English):** The exact resources removed depend on the command and Compose model. Review volume ownership and backups before any volume-removal operation; do not treat cleanup as harmless.

### 35. Image tag और digest का उपयोग कैसे अलग है?

**उत्तर (सरल हिन्दी):** Tag पढ़ने में आसान नाम है और बदल सकती है; digest किसी content को सटीक पहचानने में मदद करता है.

**Answer (professional English):** Tags are mutable references unless registry policy prevents mutation. A digest identifies content-addressed image data and supports traceability and rollback, but deployment policy must still verify trust and compatibility.

### 36. Registry credentials को CI में कैसे सुरक्षित रखेंगे?

**उत्तर (सरल हिन्दी):** न्यूनतम अधिकार वाला identity दें, credentials को logs और source से दूर रखें, और जहाँ संभव हो short-lived federation अपनाएँ.

**Answer (professional English):** Use least-privilege identities, protected CI environments, short-lived credentials or OIDC where supported, and masked secret storage. Separate pull and publish permissions and audit access.

### 37. Docker context बदलने से पहले क्या जांचेंगे?

**उत्तर (सरल हिन्दी):** Active context और उसका endpoint देखें, ताकि command गलती से गलत daemon/host पर न चले.

**Answer (professional English):** A Docker context selects daemon endpoint and connection settings. Verify the active context and target environment before commands that create, modify, or remove resources.

### 38. CI pipeline में image publish से पहले कौन-से gates रखें?

**उत्तर (सरल हिन्दी):** Tests, build, vulnerability/policy checks और release identity verify करके ही image publish करें.

**Answer (professional English):** A release pipeline should use controlled source revisions, reproducible build inputs, tests, security policy checks, scoped credentials, and artifact traceability. The exact gates depend on risk and organizational policy.

## 6. Security and supply chain

### 39. Non-root user चलाने से क्या फायदा है?

**उत्तर (सरल हिन्दी):** App process को कम अधिकार मिलते हैं; फिर भी host, daemon और बाकी controls सुरक्षित रखने पड़ते हैं.

**Answer (professional English):** Running as non-root reduces privileges available to the process inside the container. It does not neutralize kernel vulnerabilities, unsafe mounts, daemon access, or application flaws.

### 40. Rootless mode और `userns-remap` में क्या अंतर है?

**उत्तर (सरल हिन्दी):** Rootless mode में daemon और containers non-root user context में चलते हैं; user namespace remapping container IDs map करता है, जबकि daemon privileged रह सकता है.

**Answer (professional English):** Rootless mode runs both daemon and containers without host root privileges, subject to prerequisites and feature constraints. User namespace remapping changes UID/GID mappings for containers but does not itself make the daemon unprivileged.

### 41. Docker socket को sensitive क्यों मानते हैं?

**उत्तर (सरल हिन्दी):** Socket से daemon को container/mount बनाने के निर्देश दिए जा सकते हैं, जिनका host पर बड़ा असर हो सकता है.

**Answer (professional English):** Control of a privileged Docker daemon can enable operations with host-level impact. Do not mount the socket into untrusted workloads or expose it without strong, authenticated access controls.

### 42. Linux capabilities, seccomp और AppArmor/SELinux क्या भूमिका निभाते हैं?

**उत्तर (सरल हिन्दी):** ये अलग-अलग स्तर पर process permissions और system calls/behavior सीमित करने में मदद करते हैं.

**Answer (professional English):** Capabilities split traditional root privileges, seccomp filters system calls, and LSM profiles such as AppArmor or SELinux constrain access. Keep defaults where suitable, add narrowly scoped exceptions, and test compatibility.

### 43. Image scanner का “no findings” result क्या security प्रमाणित करता है?

**उत्तर (सरल हिन्दी):** नहीं; scanner known issues ढूँढने में मदद करता है, लेकिन misconfiguration, secrets या unknown flaws छूट सकते हैं.

**Answer (professional English):** Scanning is one control with coverage, database, and timing limitations. Combine it with provenance review, configuration checks, runtime controls, patching, and incident response.

### 44. Secret गलती से image में चली जाए तो सही प्रतिक्रिया क्या है?

**उत्तर (सरल हिन्दी):** पहले credential revoke/rotate करें; केवल नई image बनाना पुराना exposed secret सुरक्षित नहीं करता.

**Answer (professional English):** Treat the credential as compromised: revoke or rotate it, investigate access, remove it from source/history and rebuild cleanly. Image cleanup alone does not invalidate a secret that may already have been copied.

### 45. SBOM और provenance पर trust कैसे करेंगे?

**उत्तर (सरल हिन्दी):** जानें कि किसने बनाये और किस inputs से; signature/identity और policy से verify करें.

**Answer (professional English):** Verify the attestation's identity, integrity, builder trust, source revision, and policy rather than trusting its presence. An SBOM or provenance statement is useful evidence, not proof by itself that software is safe.

## 7. Operations and expert design

### 46. `docker logs`, `inspect`, `stats` और `events` किस सवाल का जवाब देते हैं?

**उत्तर (सरल हिन्दी):** Logs app output, inspect configuration/state, stats current resource use, और events Docker lifecycle changes दिखाते हैं.

**Answer (professional English):** These observability surfaces answer different questions and have retention/driver limitations. Correlate them with application, host, network, and platform telemetry; redact secrets before sharing.

### 47. Container storage driver और volume में क्या अंतर है?

**उत्तर (सरल हिन्दी):** Storage driver image layers और container writable layer की filesystem behavior संभालता है; volume अलग persistent data store है.

**Answer (professional English):** The storage backend manages image and container filesystem layers, whereas a volume is a mount with its own lifecycle for application data. Choose volumes for appropriate persistent workloads and use supported storage configuration for the platform.

### 48. Docker Swarm और Kubernetes कैसे चुनेंगे?

**उत्तर (सरल हिन्दी):** जरूरत, team skill, availability, ecosystem और संचालन क्षमता देखकर चुनें; कोई platform हर workload के लिए सही नहीं.

**Answer (professional English):** Swarm and Kubernetes provide different orchestration models and ecosystems. Compare service discovery, scheduling, rollout, policy, availability, support, and operational cost against actual requirements.

### 49. Rollback के लिए सिर्फ पुराना image digest काफी क्यों नहीं हो सकता?

**उत्तर (सरल हिन्दी):** App image वापस जा सकती है, लेकिन database schema या data migration पीछे compatible न हो.

**Answer (professional English):** Artifact rollback does not automatically reverse stateful changes. Use backward-compatible migrations where possible, preserve recovery points, and rehearse both application and data recovery.

### 50. Production Docker release को किन बातों से judge करेंगे?

**उत्तर (सरल हिन्दी):** सिर्फ container start होना नहीं—सुरक्षा, health, limits, data recovery, monitoring, rollout और rollback भी जांचें.

**Answer (professional English):** Assess the release end-to-end: artifact identity, least privilege, runtime configuration, resource policy, network exposure, persistence, observability, recovery, ownership, and a tested rollback path.

## 8. Scenario-based questions

### 51. Container `running` है, लेकिन browser से service नहीं खुलती। क्या करेंगे?

**उत्तर (सरल हिन्दी):** पहले app logs और अंदर का listener देखें; फिर container port, host port mapping, bind address, firewall और routing verify करें.

**Answer (professional English):** Confirm the process is listening on the expected container interface and port, then inspect published-port configuration and host reachability. Check firewall/proxy/routing and test locally before changing exposure; avoid publishing publicly as a blind fix.

### 52. Container recreate करने के बाद database का data गायब है। अगला कदम?

**उत्तर (सरल हिन्दी):** Container inspect करके mount verify करें; backup/restore स्थिति जांचें और durable storage लगाएँ, फिर recreate/restore test करें.

**Answer (professional English):** Determine whether the data was written only to the container layer or to the intended volume and whether the same volume was mounted. Protect the remaining data, restore from a verified backup if needed, and test persistence across replacement before calling it fixed.

### 53. Image बहुत बड़ी है और build धीमा हो गया है। क्या सुधार करेंगे?

**उत्तर (सरल हिन्दी):** Build context और `.dockerignore` जांचें, layers/cache समझें, अनावश्यक dependencies हटाएँ और जरूरत हो तो multi-stage build करें.

**Answer (professional English):** Measure the build context and layer contents first. Improve cache-friendly instruction ordering, exclude irrelevant inputs, use appropriate multi-stage builds, and retain required runtime files and debuggability.

### 54. Secret build के बाद image में मिल गया। Incident response क्या है?

**उत्तर (सरल हिन्दी):** Secret revoke/rotate करें, exposure जांचें, source से हटाएँ और build secret mechanism से नई image बनाएं.

**Answer (professional English):** Assume the secret is compromised and rotate it before cleanup. Review registry access and artifact history, remove unsafe build inputs, rebuild with a secret mount, scan, and release a clean artifact.

### 55. Container बार-बार OOM/restart हो रहा है। कैसे diagnose करेंगे?

**उत्तर (सरल हिन्दी):** Logs, exit state, `docker stats`, host memory और configured limit को साथ देखकर workload और limit दोनों की जांच करें.

**Answer (professional English):** Correlate container state and logs with memory telemetry, host pressure, cgroup limits, and workload changes. Profile usage and size limits from evidence; increasing limits alone may move failure to the host.

### 56. Compose में API कभी-कभी database से पहले शुरू होकर fail होती है।

**उत्तर (सरल हिन्दी):** `depends_on` को readiness न मानें; health check और app के bounded retry/timeout behavior को ठीक करें.

**Answer (professional English):** Model health-aware startup where available, but make the application tolerate dependency startup and transient failure with bounded retries and clear timeouts. Avoid unbounded retry loops that hide persistent faults.

### 57. एक container दूसरे को IP से reach करता था, recreate के बाद fail हो गया।

**उत्तर (सरल हिन्दी):** Shared user-defined network जांचें और stable service/container DNS name इस्तेमाल करें, IP hard-code न करें.

**Answer (professional English):** Verify that both containers are attached to the expected network and use service discovery rather than an ephemeral address. Check the target service port and application DNS caching/retry behavior.

### 58. Image `amd64` पर चलती है पर `arm64` पर fail होती है।

**उत्तर (सरल हिन्दी):** Image manifest, selected platform, native dependencies और architecture-specific binaries जांचें.

**Answer (professional English):** Inspect the published platform variants and build output, then validate native dependencies and runtime behavior on the target architecture. Emulation can aid builds/tests but is not a substitute for representative native validation.

### 59. `latest` tag से deployment का content बदल गया। Release कैसे सुधारेंगे?

**उत्तर (सरल हिन्दी):** Reviewed version और deployed digest record करें; mutable tag को अकेला production identity न रखें.

**Answer (professional English):** Promote immutable artifact identity through the pipeline, capture the digest, and deploy that reviewed content. Add registry/tag policy and a rollback reference; verify the artifact before rollout.

### 60. Scanner ने base image में critical vulnerability दिखाई।

**उत्तर (सरल हिन्दी):** Severity और exploitability policy से triage करें, patched base image पर rebuild/test करें और verified image roll out करें.

**Answer (professional English):** Establish affected packages and policy, update to an approved fixed base when available, rebuild and retest, then publish a traceable replacement. If no fix exists, document risk, compensating controls, owner, and review date.

### 61. CI build local से अलग result देता है।

**उत्तर (सरल हिन्दी):** Source revision, build context, platform, build args, cache, dependencies और toolchain inputs की तुलना करें.

**Answer (professional English):** Compare the exact commit, context, builder/platform, external inputs, secrets, and cache behavior. Make dependencies and build inputs explicit, then reproduce from a clean CI-equivalent environment.

### 62. Docker host का disk लगभग भर गया है।

**उत्तर (सरल हिन्दी):** पहले disk usage और Docker resources की जांच करें; logs, images, build cache और volumes पहचानें—बिना जांच prune न करें.

**Answer (professional English):** Measure host and Docker disk usage, identify growth sources, and map volumes to owners and retention requirements. Back up or preserve needed data before targeted cleanup; broad prune commands can remove useful artifacts or data.

### 63. `docker logs` खाली है, पर app log files बनाती है।

**उत्तर (सरल हिन्दी):** जांचें app stdout/stderr पर log कर रही है या logging driver external backend में भेज रहा है.

**Answer (professional English):** `docker logs` generally exposes the container endpoint's standard streams, subject to logging-driver behavior. Configure application logging to the platform's supported collection path and verify retention, access, and redaction.

### 64. Container healthy है, पर customers को errors मिलते हैं।

**उत्तर (सरल हिन्दी):** Health check किस चीज़ को जांचता है, उसे user request path, dependencies और error metrics से मिलाकर देखें.

**Answer (professional English):** A local health probe may not exercise the user path or critical dependencies. Correlate synthetic/user telemetry, application errors, ingress and dependency signals, then improve probes and alerts to represent service objectives.

### 65. किसी container को Docker socket mount चाहिए, क्या approve करेंगे?

**उत्तर (सरल हिन्दी):** इसे बहुत उच्च अधिकार वाला access मानें; जरूरत हटाने की कोशिश करें और विकल्प न हो तो trusted scope, isolation और audit लगाएँ.

**Answer (professional English):** Treat the socket as privileged daemon control, not an ordinary file mount. Prefer a narrower API or dedicated workflow; if unavoidable, restrict identity, host, workload, permissions, and audit, and document the residual risk.

### 66. Deployment में app rollback हो सकती है, पर schema migration नहीं।

**उत्तर (सरल हिन्दी):** पहले migration compatibility और restore plan जांचें; rollout से पहले पुराने और नए app versions के साथ schema व्यवहार test करें.

**Answer (professional English):** Plan state transitions independently from image rollout. Use expand/contract migrations or another compatibility strategy, test recovery from a representative backup, and define explicit rollback/forward-fix decisions.

### 67. Service को public करना है, पर केवल local lab में verify किया है।

**उत्तर (सरल हिन्दी):** सीधे public port न खोलें; authentication, TLS, firewall, updates, secrets, limits, monitoring और incident/rollback plan review करें.

**Answer (professional English):** A local lab is not a production security review. Establish an approved ingress boundary and threat model, patch and scan the artifact, constrain runtime privileges, configure observability and recovery, and validate externally before exposure.

## Interview answer framework

किसी scenario में उत्तर देते समय यह क्रम अपनाएँ:

1. **Impact and scope:** कौन-सा user/service/environment प्रभावित है?
2. **Evidence:** status, logs, inspect, metrics, events और recent changes क्या बताते हैं?
3. **Boundary:** image/build, process/runtime, network, storage, host या dependency में fault कहाँ है?
4. **Safe mitigation:** पहले data और security बचाते हुए reversible कदम लें.
5. **Root cause and prevention:** test, alert, policy, runbook या architecture में क्या बदलेगा?
6. **Verification:** सुधार को measurable health/user behavior और rollback readiness से साबित करें.

## Authoritative references and documentation

Docker documentation evolves. These official references are a curated starting
point for the concepts in this repository; follow the linked section for
platform-specific prerequisites, compatibility, and current behavior.

### Docker documentation

- [Docker Docs home](https://docs.docker.com/)
- [Docker Engine architecture and administration](https://docs.docker.com/engine/)
- [Install Docker Engine](https://docs.docker.com/engine/install/)
- [Docker CLI reference](https://docs.docker.com/reference/cli/docker/)
- [Docker Engine API](https://docs.docker.com/reference/api/engine/)
- [Docker contexts](https://docs.docker.com/engine/manage-resources/contexts/)
- [Docker Desktop](https://docs.docker.com/desktop/)
- [Configure the Docker daemon](https://docs.docker.com/engine/daemon/)
- [Container lifecycle](https://docs.docker.com/engine/containers/)
- [Restart policies](https://docs.docker.com/engine/containers/start-containers-automatically/)
- [Dockerfile reference](https://docs.docker.com/reference/dockerfile/)
- [Build context and `.dockerignore`](https://docs.docker.com/build/concepts/context/)
- [Docker Build](https://docs.docker.com/build/)
- [Build cache](https://docs.docker.com/build/cache/)
- [Multi-stage builds](https://docs.docker.com/build/building/multi-stage/)
- [Build secrets](https://docs.docker.com/build/building/secrets/)
- [Multi-platform builds](https://docs.docker.com/build/building/multi-platform/)
- [Build attestations](https://docs.docker.com/build/metadata/attestations/)
- [Docker Compose](https://docs.docker.com/compose/)
- [Compose file reference](https://docs.docker.com/reference/compose-file/)
- [Compose secrets](https://docs.docker.com/compose/how-tos/use-secrets/)
- [Compose startup order](https://docs.docker.com/compose/how-tos/startup-order/)
- [Docker storage overview](https://docs.docker.com/engine/storage/)
- [Volumes](https://docs.docker.com/engine/storage/volumes/)
- [Bind mounts](https://docs.docker.com/engine/storage/bind-mounts/)
- [tmpfs mounts](https://docs.docker.com/engine/storage/tmpfs/)
- [Networking overview](https://docs.docker.com/engine/network/)
- [Bridge networking](https://docs.docker.com/engine/network/drivers/bridge/)
- [Macvlan networking](https://docs.docker.com/engine/network/drivers/macvlan/)
- [IPvlan networking](https://docs.docker.com/engine/network/drivers/ipvlan/)
- [Container logging](https://docs.docker.com/engine/logging/)
- [Resource constraints](https://docs.docker.com/engine/containers/resource_constraints/)
- [Docker Engine security](https://docs.docker.com/engine/security/)
- [Rootless mode](https://docs.docker.com/engine/security/rootless/)
- [User namespace remapping](https://docs.docker.com/engine/security/userns-remap/)
- [Seccomp profiles](https://docs.docker.com/engine/security/seccomp/)
- [AppArmor profiles](https://docs.docker.com/engine/security/apparmor/)
- [Protect daemon access](https://docs.docker.com/engine/security/protect-access/)
- [Dockerfile health checks](https://docs.docker.com/reference/dockerfile/#healthcheck)
- [Docker Hub](https://docs.docker.com/docker-hub/)
- [Docker Scout](https://docs.docker.com/scout/)
- [Docker Hardened Images](https://docs.docker.com/dhi/)
- [Docker Swarm mode](https://docs.docker.com/engine/swarm/)

### Standards and related platforms

- [Open Container Initiative](https://opencontainers.org/)
- [OCI Image Specification](https://github.com/opencontainers/image-spec)
- [OCI Runtime Specification](https://github.com/opencontainers/runtime-spec)
- [Linux namespaces manual](https://man7.org/linux/man-pages/man7/namespaces.7.html)
- [Linux cgroup v2 documentation](https://docs.kernel.org/admin-guide/cgroup-v2.html)
- [Kubernetes concepts](https://kubernetes.io/docs/concepts/)
- [GitHub Actions security hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

For repository-specific labs and exercises, start from the corresponding module
links in the concept map above. Always verify the latest official guidance
before applying a command or design to a production environment.

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
