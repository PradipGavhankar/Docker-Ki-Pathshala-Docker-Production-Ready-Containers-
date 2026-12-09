# 03 — CLI, images and containers

> **Simple words:** Docker commands से image डाउनलोड, container शुरू, उसकी
> हालत देख और जरूरत पूरी होने पर उसे साफ किया जा सकता है.

**Professional English:** The Docker CLI sends lifecycle and inspection
requests to the Docker daemon. An image reference identifies an artifact;
creating or running a container adds runtime state without changing the image.

## रोज़मर्रा के commands

```sh
docker pull nginx:alpine
docker image ls
docker image inspect nginx:alpine
docker run -d --name web -p 127.0.0.1:8080:80 nginx:alpine
docker ps
docker ps -a
docker logs --tail 50 web
docker exec -it web sh
docker stop web
docker rm web
```

`docker exec` चल रहे container में नया process शुरू करता है; यह container को
debug करने का एक तरीका है, स्थायी configuration बदलने का नहीं.

## Image names और tags

Image reference में registry, namespace/repository और tag/digest हो सकते हैं.
यदि tag नहीं दिया जाए तो CLI आम तौर पर `latest` मानता है; `latest` अपने-आप
सबसे नया सुरक्षित या reproducible build होने की गारंटी नहीं देता.

- Human-readable release के लिए versioned tags रखें.
- Deployments के लिए reviewed immutable digest से exact artifact identify करें.
- Base image updates और vulnerability advisories को नियमित review करें.

## Lifecycle mental model

`create` container configuration तैयार करता है; `start` उसे चलाता है; `stop`
process को रोकता है; `rm` container metadata/writable layer हटाता है। `run`
आमतौर पर create + start करता है। `--rm` exit के बाद container को स्वतः हटाता है.

```sh
docker inspect --format '{{.State.Status}}' web
docker image history nginx:alpine
docker stats --no-stream
```

## Docker contexts और Engine API

Docker CLI एक या अधिक Docker daemons से बात कर सकता है। Context में daemon
endpoint और उससे जुड़ी connection settings होती हैं; गलत active context पर
command चलाने से local की जगह remote host बदल सकता है.

```sh
docker context ls
docker context show
docker context inspect CONTEXT
docker version
```

`CONTEXT` placeholder को सूची में दिख रहे context name से बदलें। किसी context
को बदलने से पहले उसका endpoint और owner verify करें। CLI और SDKs, Docker Engine
API के जरिए daemon को requests भेजते हैं; remote access को authenticated और
encrypted रखें—daemon API को unauthenticated network पर expose न करें.

## Cleanup सावधानी

पहले resources inspect करें, फिर केवल अपने lab resources हटाएँ:

```sh
docker ps -a
docker container rm -f web
```

`docker system prune`, `docker volume prune` और force removal व्यापक data
हटा सकते हैं। उन्हें shared/dev machine पर चलाने से पहले impact पढ़ें और
resources verify करें.

### Lab

एक नाम वाला container चलाएँ, logs/inspect देखें, उसे stop और remove करें, फिर
image को रहने दें। दो commands से verify करें कि container गया लेकिन image
अभी मौजूद है.

### अपनी समझ जाँचें

1. `docker run` कौन-से मुख्य lifecycle काम करता है?
2. `latest` tag अकेले release को भरोसेमंद तरीके से पहचानने के लिए क्यों काफी
   नहीं है?
3. किसी cleanup command से पहले कौन-से resources inspect करेंगे?

### Official reading

- [Docker CLI reference](https://docs.docker.com/reference/cli/docker/)
- [Run containers](https://docs.docker.com/engine/containers/run/)
- [Container lifecycle](https://docs.docker.com/engine/containers/)
- [Docker contexts](https://docs.docker.com/engine/manage-resources/contexts/)
- [Docker Engine API](https://docs.docker.com/reference/api/engine/)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
