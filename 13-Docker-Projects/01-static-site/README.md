# Project 01 — Containerized static site

> **सरल हिन्दी:** अपनी छोटी website को Docker image में रखो और उसे केवल अपने
> computer पर खुलने वाले port से चलाकर देखो.

**Professional English:** Build a small static website into an unprivileged
Nginx image, publish it on a loopback-only host port, and inspect the build
context and image lifecycle.

## Goal

एक छोटी static website को Nginx image में package करना, local port पर चलाना,
और build context/image behavior समझना.

## Files

इस folder का `site/index.html` page content है; `Dockerfile` इसे Nginx web root
में copy करता है और `.dockerignore` अनावश्यक build-context files रोकता है.

## Build and run

```sh
docker build --pull --tag pathshala-static-site:dev .
docker run --rm --name pathshala-site \
  --read-only \
  --tmpfs /tmp:rw,noexec,nosuid,size=32m \
  --cap-drop=ALL \
  --security-opt no-new-privileges:true \
  --memory=128m --cpus=0.5 --pids-limit=64 \
  -p 127.0.0.1:8080:8080 pathshala-static-site:dev
```

दूसरे terminal में `http://127.0.0.1:8080` खोलें या:

```sh
curl --fail http://127.0.0.1:8080/
```

## Challenges

- HTML में अपना message जोड़ें और image rebuild करें.
- `.dockerignore` में `.git` और local editor files ignore करें.
- `docker image history` और `docker image inspect` देखें.
- Container को `--read-only` के साथ चलाने का प्रयास करें; यदि Nginx को
  temporary writable paths चाहिएँ तो सही tmpfs mounts का अध्ययन करें.

## Acceptance criteria

- Build local context से सफल हो और page browser/curl में खुले.
- Host port केवल loopback पर published हो.
- Source change rebuild के बाद दिखाई दे.
- Stop/remove के बाद image और container के बीच अंतर समझा सकें.

यह local exercise है, production deployment का प्रमाण नहीं। Release pipeline
में base image को approved digest से pin करें, scan/attest करें, और platform
पर TLS, ingress, monitoring, rollout तथा rollback controls configure करें.

## Cleanup

Foreground container को `Ctrl+C` से रोकें। `--rm` के कारण container हट जाता
है; image को जानबूझकर रखना या हटाना आपका निर्णय है.

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
