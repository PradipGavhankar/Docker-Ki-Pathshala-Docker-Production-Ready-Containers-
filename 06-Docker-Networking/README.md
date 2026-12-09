# 06 — Container networking

> **Simple words:** Network containers के बीच सड़क जैसा है। Port वह दरवाज़ा है
> जिससे बाहर का browser app तक पहुँच सकता है.

**Professional English:** Docker networks provide connectivity and name
resolution between containers. Publishing a port creates a host-to-container
path; its bind address and surrounding firewall determine who can reach it.

Containers networks के माध्यम से एक-दूसरे और बाहरी services से communicate
करते हैं। User-defined bridge networks में Compose/service DNS नाम से
communication कर सकते हैं; container IP को configuration में hard-code न करें.

## मुख्य विचार

- **Port publishing:** Host port को container port से map करना; exposure का
  असर host interface/bind address पर निर्भर करता है.
- **Bridge:** Single Docker host पर सामान्य isolation/networking विकल्प.
- **User-defined bridge:** Network के containers के लिए name-based discovery.
- **Host/none:** अलग isolation trade-offs; use-case के अनुसार चुनें.
- **Overlay:** Docker Swarm nodes के बीच multi-host networking.
- **Macvlan/ipvlan:** खास network-integration जरूरतों के लिए drivers; इन्हें
  चुनने से पहले host, switch और IP-addressing requirements समझें। Macvlan की
  platform support सीमित है; अपने target host की official requirements देखें.
- **Compose network:** Compose application services के लिए network lifecycle.

## Lab: user-defined network और DNS

```sh
docker network create pathshala-net
docker run -d --name site --network pathshala-net nginx:alpine
docker run --rm --network pathshala-net busybox:1.36 \
  wget -qO- http://site
docker network inspect pathshala-net
docker rm -f site
docker network rm pathshala-net
```

इस lab में host port publish नहीं हुआ; दूसरा container Docker network के अंदर
`site` नाम से जुड़ा। Production में image tags को reviewed versions से बदलें.

## Compose exposure समझें

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "127.0.0.1:8080:80"
```

Host-side `127.0.0.1` binding local development के लिए exposure सीमित करती है।
इसे हटाने या `0.0.0.0` पर bind करने का network/security प्रभाव पहले समझें.

### Troubleshooting prompts

1. क्या दोनों services एक साझा user-defined network पर हैं?
2. क्या app service name और container port इस्तेमाल कर रही है?
3. क्या host port पहले से उपयोग में है?
4. क्या firewall/host routing request रोक रही है?

**छोटा अभ्यास:** अपने उत्तरों में बताएं कि lab में `site` नाम क्यों काम करता
है, जबकि container का IP address याद रखने की जरूरत नहीं पड़ती.

### Official reading

- [Networking overview](https://docs.docker.com/engine/network/)
- [Bridge network driver](https://docs.docker.com/engine/network/drivers/bridge/)
- [Macvlan network driver](https://docs.docker.com/engine/network/drivers/macvlan/)
- [IPvlan network driver](https://docs.docker.com/engine/network/drivers/ipvlan/)
- [Compose networking](https://docs.docker.com/compose/how-tos/networking/)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
