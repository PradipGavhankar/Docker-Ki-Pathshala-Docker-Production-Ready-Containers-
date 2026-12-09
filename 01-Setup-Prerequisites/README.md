# 01 — Setup and prerequisites | तैयारी

इस module के अंत तक Docker CLI daemon से बात कर सकेगा और आप बिना वास्तविक
credentials या production data के सुरक्षित local labs चला सकेंगे.

> **Simple words:** Docker चलाने के लिए Docker वाला software install होना चाहिए।
> Install में parent/teacher या computer administrator की मदद लें; admin access
> मिले तो उसे केवल भरोसेमंद लोगों के लिए रखें.

**Professional English:** Docker needs a supported installation of Docker
Desktop or Docker Engine, plus a working CLI-to-daemon connection. Installation
steps depend on the operating system, so use the current official guide for
your platform instead of an old copied command.

## Installation चुनें

- **Windows/macOS:** [Docker Desktop install guide](https://docs.docker.com/desktop/)
  में अपने OS की prerequisites और installation steps देखें.
- **Linux:** अपने distribution के लिए [Docker Engine installation guide](https://docs.docker.com/engine/install/)
  चुनें। Package source और supported versions वहीं verify करें.
- **Cloud/CI host:** केवल supported, controlled runner और approved installation
  method का उपयोग करें; shared host पर Docker daemon access बहुत शक्तिशाली है.

Docker Desktop में Engine, CLI और Compose plugin आते हैं। Linux Engine की
installation steps को अपने distribution के official Docker guide से follow
करें; किसी पुराने one-line install tutorial को blindly न चलाएँ.

## Installation verify करें

```sh
docker --version
docker compose version
docker info
docker run --rm hello-world
```

`docker info` daemon/configuration का सार दिखाता है। Linux पर permission error
आए तो Docker socket/group का अर्थ समझे बिना permissions व्यापक न करें. Docker
group membership root-level access दे सकती है.

## Safe lab checklist

- Disposable local project और non-sensitive data से अभ्यास करें.
- Images official/verified source से चुनें; नाम और tag inspect करें.
- Host directories mount करने से पहले mount path और write access जाँचें.
- Docker daemon API को public/untrusted network पर expose न करें.
- Test के बाद केवल अपने lab के containers, networks और volumes हटाएँ.
- Secrets को Dockerfile, Git, image layers या command history में न लिखें.

### Lab

```sh
docker run --rm --name pathshala-test alpine:3.21 echo "Docker is ready"
docker ps --all
```

Tag उदाहरण के लिए है; अपने समय पर current supported Alpine tag official image
listing से verify करें। `--rm` container हटाता है, image नहीं.

### अपनी समझ जाँचें

1. `docker --version` और `docker info` में कौन-सी अलग जानकारी मिलती है?
2. Docker group में किसी user को जोड़ने से पहले सुरक्षा के बारे में क्या
   समझना चाहिए?
3. क्या `--rm` image को भी हटाता है?

### Official reading

- [Install Docker Engine](https://docs.docker.com/engine/install/)
- [Install Docker Desktop](https://docs.docker.com/desktop/)
- [Docker CLI reference](https://docs.docker.com/reference/cli/docker/)
- [Docker Compose installation](https://docs.docker.com/compose/install/)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
