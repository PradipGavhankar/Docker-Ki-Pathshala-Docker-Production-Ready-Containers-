# 05 — Storage and persistence

> **Simple words:** Container एक इस्तेमाल होने वाला डिब्बा है। Container हट जाए
> तब भी जरूरी files बचानी हों तो उन्हें volume में रखें—जैसे काम की चीजें अलग
> सुरक्षित बक्से में रखना.

**Professional English:** A container's writable layer is tied to that
container's lifecycle. Volumes, bind mounts, and tmpfs each have different
ownership and persistence behavior; choose a mount based on the data's
lifecycle and required host access.

Container writable layer container के lifecycle से जुड़ी होती है; container
हटाने पर उस layer का data भी खो सकता है। Persistent या host-shared data के लिए
ज़रूरत के अनुसार mount चुनें.

| Mount | कहाँ उपयोग करें | मुख्य ध्यान |
|---|---|---|
| Named volume | Database/application persistent data | Docker volume lifecycle manage करता है |
| Bind mount | Source code या host files को container में देना | Host path सीधे साझा होता है; access सीमित रखें |
| tmpfs | अस्थायी, memory-backed data | Container/host lifecycle के बाद data नहीं रहता |
| Writable layer | अस्थायी runtime files | Durable data के लिए नहीं |

## Lab: named volume का lifecycle

```sh
docker volume create pathshala-data
docker run --rm -v pathshala-data:/data alpine:3.21 \
  sh -c 'echo persistent > /data/example.txt'
docker run --rm -v pathshala-data:/data alpine:3.21 cat /data/example.txt
docker volume inspect pathshala-data
```

दूसरे container में file दिखना persistence को demonstrate करता है। Volume
हटाने का अभ्यास केवल disposable lab volume पर करें.

## Compose named volume

```yaml
services:
  app:
    image: nginx:alpine
    volumes:
      - site-data:/usr/share/nginx/html:ro

volumes:
  site-data:
```

`ro` container को read-only mount देता है। Application को वास्तव में write
करना है तो mount mode और permissions उसी जरूरत के अनुसार तय करें.

### सोचें

- Database का data container filesystem में क्यों नहीं रखना चाहिए?
- Development source code के लिए bind mount कब उपयोगी है?
- क्या mount में sensitive host directory container को दिख रही है?

**छोटा अभ्यास:** disposable lab volume में लिखी file को नया container बनाकर
पढ़ें। फिर बताएं कि container हटाने और volume हटाने का असर अलग क्यों है.

### Official reading

- [Storage overview](https://docs.docker.com/engine/storage/)
- [Volumes](https://docs.docker.com/engine/storage/volumes/)
- [Bind mounts](https://docs.docker.com/engine/storage/bind-mounts/)
- [tmpfs mounts](https://docs.docker.com/engine/storage/tmpfs/)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
