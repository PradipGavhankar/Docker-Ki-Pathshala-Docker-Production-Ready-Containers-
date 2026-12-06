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

### Official reading

- [Docker Build with GitHub Actions](https://docs.docker.com/build/ci/github-actions/)
- [Build attestations](https://docs.docker.com/build/metadata/attestations/)
- [Docker Scout](https://docs.docker.com/scout/)
- [GitHub Actions security hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)
