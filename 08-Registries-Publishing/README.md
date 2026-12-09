# 08 — Registries and image distribution

> **Simple words:** Registry images की library है। आप वहाँ image रख सकते हैं
> और अनुमति होने पर दूसरी machine पर ला सकते हैं.

**Professional English:** A registry stores and distributes container
artifacts. Tags are convenient names that may move; a digest identifies
specific image content and is useful for traceable releases.

Registry container images को store और distribute करती है। Docker Hub, cloud
providers और private registries सामान्य विकल्प हैं। Authentication, retention,
access policy और vulnerability controls संगठन के अनुसार तय करें.

## Safe publish workflow

1. Build और test के बाद image का नाम/version तय करें.
2. Vulnerabilities, base image और licenses/policies review करें.
3. Registry में न्यूनतम आवश्यक permissions वाले identity से authenticate करें.
4. Versioned tag publish करें; mutable `latest` को अकेला deployment reference
   न बनाएं.
5. Deployed artifact को digest से identify/verify करें.
6. Release notes, provenance/attestations और retention policy सुरक्षित रखें.

### CLI shape

```sh
docker login REGISTRY_HOST
docker build --tag REGISTRY_HOST/TEAM/APP:VERSION .
docker push REGISTRY_HOST/TEAM/APP:VERSION
docker pull REGISTRY_HOST/TEAM/APP:VERSION
docker image inspect REGISTRY_HOST/TEAM/APP:VERSION
```

`REGISTRY_HOST`, `TEAM`, `APP` और `VERSION` placeholders हैं—इन्हें अपने
approved registry values से बदलें। Password/credential command text में न
लिखें; supported credential helper या CI secret integration इस्तेमाल करें.

## Tags और digests

Tag इंसानों के लिए सुविधाजनक नाम है और registry में move हो सकता है। Digest
content-addressed reference है और exact artifact की पहचान में मदद करता है.
Release process में image digest capture करके deployment input के रूप में
उपयोग करें.

### अपनी समझ जाँचें

1. Registry में push करने से पहले किन दो checks को करना जरूरी है?
2. Tag और digest में कौन-सा बदल सकता है और कौन exact image content पहचानता है?
3. Login credential को command text में लिखना जोखिम भरा क्यों है?

### Official reading

- [Docker Hub](https://docs.docker.com/docker-hub/)
- [Docker Hub repositories](https://docs.docker.com/docker-hub/repos/)
- [Image digests](https://docs.docker.com/dhi/core-concepts/digests/)
- [Build attestations](https://docs.docker.com/build/metadata/attestations/)

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
