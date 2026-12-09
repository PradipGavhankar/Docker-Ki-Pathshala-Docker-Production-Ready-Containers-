# Project 04 — Secure image delivery pipeline

> **सरल हिन्दी:** Code की जाँच और test के बाद ही image भेजो; हर release को
> पहचानने और जरूरत पड़ने पर वापस जाने का तरीका रखो.

**Professional English:** Create a CI pipeline that tests, builds, scans, and
publishes an approved image with least-privilege credentials and a traceable
digest.

## Goal

Create a CI pipeline that tests an application, builds its image, scans/policies
the artifact and publishes only approved releases. Use GitHub Actions or another
approved CI platform and a registry you control.

This folder contains a dependency-free HTTP sample (`/` and `/healthz`) and a
commented Dockerfile for exercising the build and image-review stages locally.

## Build and run the sample

```sh
docker build --pull --tag pathshala-release-demo:dev .
docker run --rm --name pathshala-release-demo \
  --read-only \
  --cap-drop=ALL \
  --security-opt no-new-privileges:true \
  --memory=128m --cpus=0.5 --pids-limit=64 \
  -p 127.0.0.1:8082:8080 pathshala-release-demo:dev
```

In another terminal, check `http://127.0.0.1:8082/healthz` and inspect the
container health and logs. The endpoint and image are learning fixtures; they
are not a complete CI system or a production service.

## Pipeline requirements

1. Run lint/tests before building the release artifact.
2. Build with BuildKit; use `.dockerignore` and multi-stage builds where useful.
3. Avoid secrets in build args, layers, logs and PR workflows.
4. Scan the built image and define a reviewed policy for findings/exceptions.
5. Authenticate with least privilege; prefer short-lived/OIDC credentials where
   your registry supports them.
6. Publish only from a protected branch/tag, with version + commit metadata.
7. Record the pushed digest, SBOM and provenance/attestations where supported.
8. Deployment consumes the reviewed digest and has an explicit rollback path.
9. Pin third-party CI actions by full commit SHA and document how they are
   updated.

## Verification

- A pull request can test/build without registry publish credentials.
- A protected release produces one traceable image digest.
- Failed tests or policy checks prevent publication.
- Logs do not disclose tokens or sensitive environment values.
- A reviewer can trace source commit → CI run → digest → deployment reference.

Do not treat a successful image build or a clean scan as proof that an
application is secure. Review runtime configuration, provenance, operational
controls and residual risks.

For production, have CI supply an approved base-image digest, build from a
protected source revision, publish only after policy gates pass, and promote the
same reviewed digest through environments. Do not store credentials in this
directory or in Docker build arguments.

### Official reading

- [Docker Build with GitHub Actions](https://docs.docker.com/build/ci/github-actions/)
- [Build attestations](https://docs.docker.com/build/metadata/attestations/)
- [Docker Scout](https://docs.docker.com/scout/)
- [GitHub Actions security hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
