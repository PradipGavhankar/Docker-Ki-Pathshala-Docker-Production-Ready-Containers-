# Project 07 — Java HTTP service with a JRE-only runtime

> **सरल हिन्दी:** Java source को JDK stage में compile करो और final image में सिर्फ app की compiled class तथा JRE रखो.

**Professional English:** Compile a dependency-free Java HTTP service in a multi-stage build and run it as a non-root identity on a JRE-only image with bounded JVM memory and a health check.

## Build and run

```sh
docker build --pull --tag pathshala-java-api:dev .
docker run --rm --name pathshala-java-api \
  --read-only --tmpfs /tmp:rw,noexec,nosuid,size=32m \
  --cap-drop=ALL --security-opt no-new-privileges:true \
  --memory=256m --cpus=0.5 --pids-limit=64 \
  -p 127.0.0.1:8085:8080 pathshala-java-api:dev
```

Check `http://127.0.0.1:8085/` and `http://127.0.0.1:8085/healthz`. The health
probe uses the Java HTTP client already in the runtime; it starts a short-lived
JVM, so tune probe frequency for the target workload.

## Production review

- The JDK is excluded from the runtime stage; the application runs as UID 10001.
- `JAVA_TOOL_OPTIONS` caps heap relative to the container memory limit; load-test
  heap, native memory, thread and request limits together.
- The server uses a bounded thread pool and shuts down active work on SIGTERM.
- Set approved JDK/JRE digests through release CI; scan and update both images.

This tiny JDK HTTP server is an educational example. Enterprise services also
need application-level authentication, structured telemetry, externalized
configuration, dependency and license review, operational ownership, and
tested release and recovery controls.

### Official reading

- [Docker multi-stage builds](https://docs.docker.com/build/building/multi-stage/)
- [Docker build best practices](https://docs.docker.com/build/building/best-practices/)
- [Java container memory guidance](https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
