# 11 — CI/CD with GitHub Actions

> **Simple words:** CI/CD एक कारखाने की तरह है: code जाँचता है, app की परीक्षा
> करता है, फिर सही image को सुरक्षित तरीके से भेजता है.

**Professional English:** A container CI/CD pipeline validates source,
builds and tests an image, applies security and release policies, and publishes
a traceable artifact using narrowly scoped credentials.

Container CI pipeline में source verification, tests, image build, security
checks और controlled publishing रखें। Publish केवल protected branch/tag से
करें और credentials को approved CI secrets/OIDC flow से दें.

## Recommended stages

```text
Checkout → lint/test → build → scan/policy → push → deploy by digest
```

- Dependencies/base images को review और version करें.
- BuildKit cache उपयोग करें; cache को trusted workflow scope तक सीमित रखें.
- Least-privilege token रखें; fork/PR workflow में registry secrets उपलब्ध न
  कराएँ.
- Tags commit SHA/release version से बनाएं; deployment digest record करें.
- SBOM/provenance attestations और scan policy को organization standards के
  अनुरूप जोड़ें.
- Third-party GitHub Actions को full commit SHA पर pin करें और नियमित update
  करें.

## Workflow design exercise

इस module में अभी workflow template जानबूझकर hard-code नहीं किया गया है—registry,
platform, release policy और credential model हर repository में अलग होते हैं.
Project [04 — Secure delivery pipeline](../13-Docker-Projects/04-secure-delivery-pipeline/README.md)
में अपने runner/registry के अनुसार workflow बनाएं.

Release pipeline deploy न करे जब तक artifact digest, scan result और deployment
approval/policy अपेक्षित हों. CI log में secrets या private registry tokens
print न हों.

### अपनी समझ जाँचें

1. Pull request workflow को registry publish credentials क्यों नहीं मिलने
   चाहिए?
2. Release के बाद digest record करने से कौन-सी traceability मिलती है?
3. किसी third-party GitHub Action को full commit SHA पर pin करने का क्या लाभ है?

### Official reading

- [Docker Build with GitHub Actions](https://docs.docker.com/build/ci/github-actions/)
- [GitHub Actions build-push-action](https://github.com/docker/build-push-action)
- [GitHub Actions security hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)
- [Build attestations](https://docs.docker.com/build/metadata/attestations/)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
