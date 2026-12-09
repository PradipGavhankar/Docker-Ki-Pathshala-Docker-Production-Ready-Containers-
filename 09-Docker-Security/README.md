# 09 — Container security

> **Simple words:** घर की चाबी सबको नहीं देते। वैसे ही container को सिर्फ जरूरी
> permission दें और app का password image या GitHub में न रखें.

**Professional English:** Container security is a set of layered controls
across the image supply chain, daemon, runtime identity, mounts, network, and
secrets. No single image scan or container setting proves an application
secure.

Container security layered practice है। Image provenance, host/daemon security,
runtime permissions, network exposure और secret handling सभी महत्वपूर्ण हैं.
Container को स्वतः सुरक्षित sandbox न मानें.

## Secure-by-default checklist

- Official/verified, maintained base images और reviewed dependencies चुनें.
- Versioned inputs रखें; release artifact और base image को digest से pin/verify
  करने की policy अपनाएँ.
- App को non-root `USER` से चलाएँ; जहाँ उपयुक्त हो capabilities drop करें और
  `no-new-privileges` enable करें.
- Writable filesystem, mounts, published ports और Linux capabilities न्यूनतम
  रखें; CPU/memory constraints भी तय करें.
- Secrets को image, Dockerfile, Git, build args या logs में न रखें. Runtime
  secrets manager/Compose secrets/BuildKit secret mounts का use-case के अनुसार
  उपयोग करें.
- Docker daemon socket/API को untrusted users/containers से सुरक्षित रखें.
- Images scan करें; SBOM, provenance, update and remediation process रखें.
- Rootless mode / user namespace support को platform compatibility सहित evaluate
  करें; यह हर threat को समाप्त नहीं करता.

## Docker daemon का अधिकार

Docker daemon तक पहुंच filesystem, mounts और containers पर अत्यधिक अधिकार दे
सकती है। Docker group को केवल trusted administrators दें। Unauthenticated
daemon TCP endpoint expose न करें; remote access के लिए official secure access
guidance follow करें.

## Image inspection lab

```sh
docker image inspect nginx:alpine
docker scout quickview nginx:alpine
```

Docker Scout availability/entitlements environment के अनुसार बदल सकते हैं।
Scan output को release gate बनाने से पहले policy, severity triage और exception
process निर्धारित करें.

### अपनी समझ जाँचें

1. Image में गलती से secret चला जाए तो उसे केवल नई image बनाकर ठीक क्यों नहीं
   माना जा सकता?
2. Docker daemon socket को sensitive access क्यों समझना चाहिए?
3. Rootless mode किन जोखिमों को कम कर सकता है, और क्या गारंटी नहीं देता?

### Official reading

- [Docker Engine security](https://docs.docker.com/engine/security/)
- [Rootless mode](https://docs.docker.com/engine/security/rootless/)
- [Protect Docker daemon access](https://docs.docker.com/engine/security/protect-access/)
- [Docker Scout](https://docs.docker.com/scout/)
- [Build secrets](https://docs.docker.com/build/building/secrets/)
- [Compose secrets](https://docs.docker.com/compose/how-tos/use-secrets/)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
