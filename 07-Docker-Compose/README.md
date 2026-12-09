# 07 — Docker Compose

> **Simple words:** कई app containers को साथ चलाना हो तो Compose उनकी टीम का
> coach जैसा है—एक file में बताइए किसे चलाना है और कौन किससे बात करेगा.

**Professional English:** Compose models a multi-container application in a
YAML file and provides commands to validate and manage its services, networks,
and volumes. It does not by itself provide every production control.

Compose एक YAML model से multi-container application के services, networks,
volumes और configuration को define और manage करता है। एक command से stack
start, inspect, log, rebuild और stop किया जा सकता है.

![Browser से web app, फिर API और database तक Compose services का रास्ता](../Snaps/compose-services.svg)

## Compose lifecycle

```sh
docker compose config
docker compose up --build --detach
docker compose ps
docker compose logs --follow
docker compose exec app sh
docker compose down
```

`docker compose down` सामान्यतः containers और project networks हटाता है; named
volumes बचते हैं। `docker compose down --volumes` volumes भी हटा सकता है—इसे
केवल disposable data पर चलाएँ.

## Application model के प्रमुख भाग

- `services`: container-based application components
- `build` / `image`: build context या उपयोग की जाने वाली image
- `ports`: host और container port mapping
- `networks`: service communication boundaries
- `volumes`: persistent data या source mounts
- `environment` / `env_file`: runtime configuration; secrets के लिए सावधानी
- `healthcheck`: service health signal
- `depends_on`: lifecycle ordering/health conditions; application readiness
  के लिए retry logic का विकल्प नहीं
- `profiles`: optional services को activate करने का तरीका

## Compose validation lab

`07` में [Projects](../13-Docker-Projects/README.md) के API app folder से:

```sh
docker compose config
docker compose up --build --detach
docker compose ps
curl http://127.0.0.1:8080/healthz
docker compose down
```

`docker compose config` rendered model दिखाता है; ध्यान रखें कि interpolated
secrets या environment values terminal/log में दिखाई दे सकते हैं.

## Development बनाम production

Compose development, test और कुछ deployments में उपयोगी है। Production में
backup/restore, upgrades, secrets, availability, monitoring, network exposure
और operational support plan भी आवश्यक हैं। Compose file अकेले production
readiness प्रमाणित नहीं करती.

### अपनी समझ जाँचें

1. `docker compose down` और `docker compose down --volumes` में data के लिहाज़
   से क्या अंतर है?
2. `depends_on` को application retry logic का विकल्प क्यों नहीं मानना चाहिए?
3. Database service का port host पर publish किए बिना API उससे कैसे बात कर सकती
   है?

### Official reading

- [Docker Compose overview](https://docs.docker.com/compose/)
- [Compose file reference](https://docs.docker.com/reference/compose-file/)
- [Compose quickstart](https://docs.docker.com/compose/gettingstarted/)
- [Compose secrets](https://docs.docker.com/compose/how-tos/use-secrets/)
- [Compose startup order](https://docs.docker.com/compose/how-tos/startup-order/)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
