# 04 — Dockerfile and image builds

> **Simple words:** Dockerfile एक recipe है: इसमें लिखा होता है कि app की
> files और जरूरतें जोड़कर image कैसे बनानी है.

**Professional English:** A Dockerfile describes repeatable image build steps.
BuildKit evaluates the Dockerfile and build context, reuses eligible cache
entries, and produces an image artifact.

Dockerfile image बनाने के निर्देशों वाला text file है। BuildKit आधुनिक Docker
builds का default engine है; `docker build` source context और Dockerfile से
image बनाता है.

> **Simple words:** Dockerfile एक recipe है। Docker उस recipe और चुनी हुई files
> से image बनाता है.

![Source files और Dockerfile से builder image बनाता है](../Snaps/dockerfile-build-flow.svg)

## आम instructions

| Instruction | उपयोग |
|---|---|
| `FROM` | Base image / build stage |
| `WORKDIR` | Working directory |
| `COPY` | Build context से files image में copy करना |
| `RUN` | Build के समय command चलाना |
| `ENV`, `ARG` | Runtime environment और build-time parameter |
| `EXPOSE` | Intended listening port का metadata |
| `USER` | Default runtime user |
| `CMD`, `ENTRYPOINT` | Default process और arguments |
| `HEALTHCHECK` | Container health check (जब उपयुक्त हो) |

`EXPOSE` host port publish नहीं करता। Port publish runtime/Compose configuration
में होता है। `ARG` और `ENV` secrets store करने की जगह नहीं हैं.

## Minimal example

```dockerfile
FROM nginx:alpine
COPY ./site/ /usr/share/nginx/html/
```

```text
site/
└── index.html
```

```sh
docker build --tag pathshala-site:dev .
docker image inspect pathshala-site:dev
docker run --rm -p 127.0.0.1:8080:80 pathshala-site:dev
```

## Build quality

- `.dockerignore` में `.git`, local build output और secrets exclude करें.
- Stable, minimal base image चुनें; dependencies और build inputs को review करें.
- Layer/cache reuse के लिए dependency manifests को source से पहले copy करें.
- Multi-stage build से compilers/test tools को final runtime image से अलग रखें.
- Build secrets के लिए BuildKit secret mounts इस्तेमाल करें; `ARG`/`COPY` नहीं.
- Builder lint/check सुविधाएँ और image vulnerability analysis अपनाएँ.
- Multi-platform release में target architecture और native dependencies validate करें.
- Image size घटाने के साथ reproducibility, debuggability और updates भी देखें.

### Lab: build cache का निरीक्षण

```sh
docker build --progress=plain --tag pathshala-site:dev .
docker image history pathshala-site:dev
```

फिर source file बदलकर rebuild करें। Build output में देखें कि कौन-से steps cache
से आए और कौन-से दोबारा चले.

### अपनी समझ जाँचें

1. `.dockerignore` किस चीज़ को सीमित करता है?
2. `EXPOSE` और `-p` में क्या अंतर है?
3. Multi-stage build में build tools को final image से अलग रखने का क्या लाभ
   हो सकता है?

### आगे बढ़ें

Project [01 — Static site](../13-Docker-Projects/01-static-site/README.md) में
Dockerfile और `.dockerignore` खुद बनाकर image build करें.

### Official reading

- [Docker Build overview](https://docs.docker.com/build/)
- [Dockerfile reference](https://docs.docker.com/reference/dockerfile/)
- [Multi-stage builds](https://docs.docker.com/build/building/multi-stage/)
- [Build cache](https://docs.docker.com/build/cache/)
- [Build secrets](https://docs.docker.com/build/building/secrets/)
- [Multi-platform builds](https://docs.docker.com/build/building/multi-platform/)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
