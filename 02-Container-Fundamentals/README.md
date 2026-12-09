# 02 — Container fundamentals | मूल अवधारणाएँ

> **Simple words:** Image app चलाने के लिए packed kit जैसा है। Container उस kit
> से शुरू हुआ running process है। एक image से कई containers शुरू किए जा सकते हैं.

**Professional English:** An image is a read-only, layered package. A container
is an isolated process started from an image with runtime configuration and a
writable layer. Containers share the host kernel, so they are not virtual
machines or complete security boundaries.

![Image template और उससे चलती container का सरल चित्र](../Snaps/image-and-container.svg)

## Image और container

Image एक read-only template है, जो configuration और filesystem layers से बनती
है। Container image के ऊपर writable layer और runtime configuration के साथ
चलता हुआ instance है। एक image से कई containers बनाए जा सकते हैं.

Container के writable layer में किया गया बदलाव container हटाने के बाद नहीं
रहता। महत्वपूर्ण application data को volume या अन्य उपयुक्त storage में रखें.

## Isolation कैसे काम करता है?

Linux containers kernel namespaces और control groups (cgroups) जैसी सुविधाओं
का उपयोग करते हैं:

| अवधारणा | क्या अलग/नियंत्रित करती है |
|---|---|
| Namespaces | Process IDs, networking, mounts और अन्य views को isolate करते हैं |
| cgroups | CPU, memory और अन्य resources का accounting/limits देते हैं |
| Capabilities | पारंपरिक root privileges को छोटे permissions में बाँटती हैं |
| OCI image/runtime formats | Container images और runtimes के लिए interoperability देते हैं |

ये isolation mechanisms हैं, पूर्ण virtual machines नहीं। Kernel साझा है और
daemon/socket पर अधिकार रखने वाला user host पर बहुत शक्तिशाली हो सकता है.

## मुख्य Docker components

| Component | भूमिका |
|---|---|
| Docker CLI | `docker` commands स्वीकार करता है |
| Docker Engine/daemon | Images, containers, networks और volumes manage करता है |
| containerd / runtime | Container lifecycle और process execution में भाग लेते हैं |
| Registry | Images store और distribute करती है |
| BuildKit | Docker builds चलाता है और build features/cache देता है |
| Compose | Multi-container application को YAML में model/manage करता है |

## Lab: image से container चलाएँ और दोनों पहचानें

यह lab एक web container को केवल host के loopback address पर publish करता है।
अगर `pathshala-web-demo` नाम पहले से इस्तेमाल हो रहा है, तो कोई दूसरा नाम
चुनकर नीचे के हर command में वही नाम रखें—किसी अनजान container को हटाएँ नहीं.

```sh
docker run --detach --name pathshala-web-demo \
  --publish 127.0.0.1:8080:80 nginx:alpine
docker ps --filter name=pathshala-web-demo
docker inspect --type=container \
  --format '{{.Config.Image}}' pathshala-web-demo
docker logs --tail 10 pathshala-web-demo
```

Browser में `http://127.0.0.1:8080` खोलें; Nginx का default welcome page दिखना
चाहिए। अगर port व्यस्त हो, तो command में `8080` को किसी खाली host port से
बदलें और browser में भी वही port खोलें. `docker inspect` image reference दिखाता
है; `docker logs` container process के logs दिखाता है.

अब container रोकें, फिर हटाएँ और image को जाँचें:

```sh
docker stop pathshala-web-demo
docker ps --all --filter name=pathshala-web-demo
docker rm pathshala-web-demo
docker image inspect nginx:alpine --format '{{.Id}}'
```

रोकने के बाद container बंद है, लेकिन `docker ps --all` में मौजूद रहता है।
`docker rm` container और उसकी writable layer हटाता है; image अलग रहती है।
आखिरी command image की local ID दिखाता है—ID और अन्य command output Docker
version तथा platform के अनुसार बदल सकते हैं.

`127.0.0.1` binding port को host loopback पर रखती है; इसे public interface पर
बदलने से exposure बदल जाएगा। `nginx:alpine` सीखने के लिए tag है—production में
reviewed image और उपयुक्त digest pinning अपनाएँ.

### Check your understanding

1. Image और container में क्या अंतर है?
2. `docker stop` और `docker rm` में क्या अंतर है?
3. Docker daemon socket पर access को carefully क्यों control करना चाहिए?

**छोटा अभ्यास:** `docker inspect` से container का image reference ढूँढें।
Container हटाने के बाद image की ID फिर देखें और समझाएँ कि दोनों resources
अलग-अलग क्यों रहते हैं.

### Official reading

- [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/)
- [Namespaces and cgroups security overview](https://docs.docker.com/engine/security/)
- [Open Container Initiative](https://opencontainers.org/)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
