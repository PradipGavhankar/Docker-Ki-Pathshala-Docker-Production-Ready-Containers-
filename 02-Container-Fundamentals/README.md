# 02 — Container fundamentals | मूल अवधारणाएँ

> **Simple words:** Image cake की recipe जैसा template है। Container उसी recipe
> से बना cake नहीं, बल्कि उससे चल रहा app है—एक template से कई containers बन
> सकते हैं.

**Professional English:** A container is an isolated process created from an
image with runtime configuration. It shares the host kernel, so it is not a
virtual machine or a complete security boundary.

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

## Lab: container के अंदर और host पर

```sh
docker run -d --name web -p 127.0.0.1:8080:80 nginx:alpine
docker ps
docker inspect web
docker logs web
docker stop web
docker rm web
```

`127.0.0.1` binding port को host loopback पर रखती है; इसे public interface पर
बदलने से exposure बदल जाएगा। Image tag example है—production में reviewed,
versioned image और उपयुक्त digest pinning अपनाएँ.

### Check your understanding

1. Image और container में क्या अंतर है?
2. Container delete करने पर writable layer और named volume का क्या होता है?
3. Docker daemon socket पर access को carefully क्यों control करना चाहिए?

**छोटा अभ्यास:** ऊपर के lab में `docker inspect` से container का image नाम
ढूँढें और बताएं कि container रुकने के बाद भी image क्यों मौजूद रहती है.

### Official reading

- [Docker architecture](https://docs.docker.com/get-started/docker-overview/)
- [Namespaces and cgroups security overview](https://docs.docker.com/engine/security/)
- [Open Container Initiative](https://opencontainers.org/)
