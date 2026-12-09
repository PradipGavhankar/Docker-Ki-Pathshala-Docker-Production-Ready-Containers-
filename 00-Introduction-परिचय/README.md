# 00 — Introduction | परिचय

Docker सीखने की इस यात्रा में आपका स्वागत है। इस roadmap में theory से ज्यादा
hands-on practice है: छोटे labs से शुरुआत करें और हर concept को project में लागू
करें.

## Docker को आसान उदाहरण से समझें

सोचिए आपके पास एक recipe और खाना बनाने का डिब्बा है:

- **आपका app और उसकी files** recipe की चीजें हैं.
- **Image** recipe से बना बंद lunchbox है—उसमें app चलाने की जरूरी चीजें रखी हैं.
- **Container** उस lunchbox को खोलकर app चलाना है.
- **Registry** images रखने और बाँटने वाली library है.

यह सिर्फ समझाने का उदाहरण है; असली Docker image और container computer पर
चलने वाली चीजें हैं.

![Image एक template है और container उस template से चलती हुई copy है](../Snaps/image-and-container.svg)

## Docker क्या है?

Docker app को चलाने के लिए उसकी files और जरूरी चीजों को image में pack करके
उसे अलग-अलग computers पर चलाने में मदद करता है। **Container** उस image से
चलता हुआ app है.

**Professional English:** Docker packages an application and its dependencies
as an image, then runs that image as one or more containers. Containers share
the host operating-system kernel, so they are not full virtual machines.

एक जरूरी बात: container और virtual machine (VM) एक चीज नहीं हैं। Container
computer के operating system की कुछ बुनियादी चीजें साझा करता है। इसलिए यह अलग
डिब्बे जैसा है, लेकिन पूरे computer से अलग नहीं.

## Docker कहाँ fit होता है?

```text
Source + dependencies
        │ docker build
        ▼
     Image ── push/pull ── Registry
        │ docker run / Compose
        ▼
   Container(s) ── network / storage / logs
```

यह चित्र Docker के मुख्य सफर को दिखाता है:

![Code से image बनती है, फिर container चलती है और registry image बाँटती है](../Snaps/docker-learning-path.svg)

Docker app को pack/run करने में मदद करता है। यह अपने-आप app की गलतियाँ ठीक नहीं
करता और password बचाने या app को monitor करने का पूरा तरीका नहीं है.

## इस roadmap में आप क्या सीखेंगे?

- Docker Engine/CLI, container lifecycle और image layers
- Dockerfile, BuildKit, caching और multi-stage builds
- Persistent data, networking और Docker Compose
- Registry, CI/CD, image security और production operations
- Static site, API, multi-service stack और delivery pipeline projects

## पहले से क्या आना चाहिए?

- Basic terminal commands और files/directories
- HTTP, ports, environment variables और YAML की बुनियादी समझ
- Git का basic use; Linux knowledge मददगार है, अनिवार्य नहीं

## अपना learning setup

Docker Desktop (Windows/macOS/Linux) या supported Linux host पर Docker Engine
इस्तेमाल करें। केवल अपने local lab में commands चलाएँ; खासकर `docker run`,
volume mounts और Docker daemon access वाले examples को shared/production host
पर बिना review के न चलाएँ.

### Mini-lab: पहला container

```sh
docker version
docker run --rm hello-world
docker image ls
```

`docker run` image उपलब्ध न होने पर pull करता है, container बनाता/चलाता है और
program पूरा होने पर `--rm` के कारण container हटाता है। Image बनी रहती है.

## सीखने का तरीका

हर module में concept पढ़ें, lab स्वयं चलाएँ, output inspect करें, फिर प्रश्नों
के उत्तर अपने शब्दों में लिखें। केवल command याद न करें—जानें कि कौन-सा data
कहाँ store हुआ और cleanup से क्या हटेगा.

**नए learner के लिए:** अभी Docker install नहीं है तो पहले teacher/parent से मदद
लें। किसी अनजान command को shared या school computer पर बिना अनुमति न चलाएँ.

### छोटे शब्दों की सूची

| शब्द | आसान मतलब |
|---|---|
| Image | App चलाने का तैयार template |
| Container | उस template से चल रहा app |
| Registry | Images रखने/बाँटने की जगह |
| Volume | Container हटने के बाद भी बचने वाली data जगह |
| Port | Computer पर app तक पहुँचने का दरवाज़ा |

### अपनी समझ जाँचें

1. Image और container में क्या अंतर है?
2. कौन-सा Docker resource app image को दूसरे computer तक पहुँचाने में मदद
   करता है?
3. Container को पूरी virtual machine क्यों नहीं कहना चाहिए?

### Official reading

- [Docker overview](https://docs.docker.com/get-started/docker-overview/)
- [Docker concepts](https://docs.docker.com/get-started/docker-concepts/)
- [Docker documentation home](https://docs.docker.com/)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
