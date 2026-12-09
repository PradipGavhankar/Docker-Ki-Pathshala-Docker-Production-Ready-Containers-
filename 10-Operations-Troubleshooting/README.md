# 10 — Operations and troubleshooting

> **Simple words:** अगर app नहीं चल रहा, तो अंदाज़ा लगाने के बजाय उसकी status,
> logs और health जाँचें—जैसे बीमार दोस्त से पूछना कि कहाँ दर्द है.

**Professional English:** Container operations combine process state,
application health, logs, resource use, and dependency behavior. A running
container alone does not establish that the service is ready or reachable.

Reliable container operations में status, logs, health, resources और dependency
behavior को एक साथ देखना शामिल है। Container का `running` state application
readiness की गारंटी नहीं है.

## Useful commands

```sh
docker ps --all
docker logs --tail 100 CONTAINER
docker inspect CONTAINER
docker stats --no-stream
docker events --since 10m
docker network ls
docker volume ls
docker system df
```

`CONTAINER` placeholder को सही resource name/ID से बदलें। Logs और inspect
output में sensitive data हो सकता है; share करने से पहले redact करें.

## Failure triage

1. **Container start नहीं हुआ?** `docker ps -a`, exit code और `docker logs`
   देखें.
2. **Port unreachable?** `docker port`, host bind address, service listener और
   firewall जाँचें.
3. **Service-to-service failure?** Shared network, DNS service name और
   container port verify करें.
4. **Data गायब?** Mount type, source/destination, permissions और volume name
   inspect करें.
5. **Restart loop?** Entrypoint/command, config, dependency readiness और health
   logs देखें.
6. **Resource pressure?** `docker stats`, host metrics और configured limits
   देखें.

## Health checks और graceful shutdown

Health check app-level command/probe से health status बताता है। सही endpoint,
interval, timeout और startup grace period app behavior के अनुसार चुनें। App
को `SIGTERM` पर graceful shutdown करना चाहिए और container में foreground
process चलना चाहिए.

## Cleanup

Project Compose stack को रोकने के बाद हटाए जा रहे resource names verify करें।
Volumes में user data हो सकता है; cleanup command चलाने से पहले backup/retention
requirements समझें.

### अपनी समझ जाँचें

1. Restart loop में आप कौन-सी तीन चीजें पहले inspect करेंगे?
2. Container `running` दिखे लेकिन host request fail हो, तो किन network settings
   की जाँच करेंगे?
3. Cleanup से पहले named volume के बारे में क्या verify करना चाहिए?

### Official reading

- [Logging](https://docs.docker.com/engine/logging/)
- [Health checks](https://docs.docker.com/reference/dockerfile/#healthcheck)
- [Resource constraints](https://docs.docker.com/engine/containers/resource_constraints/)
- [Docker CLI reference](https://docs.docker.com/reference/cli/docker/)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
