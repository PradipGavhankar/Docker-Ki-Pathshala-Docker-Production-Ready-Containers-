# Manisha Gavhankar — Valentine Love Website

> **हिन्दी:** यह Valentine-themed static website खास Manisha Gavhankar के लिए
> बनाई गई है। इसमें romantic hearts और एक छोटा surprise message है।
>
> **English:** This Valentine-themed static website is made especially for
> Manisha Gavhankar, with romantic hearts and a little surprise message.

## Page / पेज

इस project में अब केवल Manisha Gavhankar का page है:

This project now contains only Manisha Gavhankar's page:

```text
http://127.0.0.1:8080/
```

Page responsive है और इसमें animated hearts तथा “Open my heart” button है।
Button दबाने पर एक extra Valentine message दिखाई देता है।

The page is responsive and includes floating hearts and an “Open my heart”
button. Clicking it reveals an extra Valentine message.

## Project files / प्रोजेक्ट फाइलें

- `../01-static-site/site/index.html` — Manisha Gavhankar का Valentine page.
- `../01-static-site/Dockerfile` — Nginx image बनाने की configuration.

HTML file और Dockerfile `01-static-site` folder में हैं। यह README project का
विवरण और उसे चलाने के निर्देश देता है।

The HTML file and Dockerfile are in the `01-static-site` folder. This README
describes the project and explains how to run it.

## Run locally with Docker / Docker से local चलाएँ

नीचे दिए commands repository root से चलाएँ:

Run these commands from the repository root:

```sh
docker build --pull --tag pathshala-valentine:dev 13-Docker-Projects/01-static-site
docker run --rm --name pathshala-valentine \
  --read-only \
  --tmpfs /tmp:rw,noexec,nosuid,size=32m \
  --cap-drop=ALL \
  --security-opt no-new-privileges:true \
  --memory=128m --cpus=0.5 --pids-limit=64 \
  -p 127.0.0.1:8080:8080 pathshala-valentine:dev
```

अब browser में page खोलें:

Open the page in your browser:

```text
http://127.0.0.1:8080/
```

Container रोकने के लिए terminal में `Ctrl+C` दबाएँ। `--rm` के कारण container
रुकने पर अपने आप remove हो जाएगा।

Press `Ctrl+C` in the terminal to stop the container. The `--rm` option removes
the container when it stops.

## Share a temporary link / अस्थायी link share करें

Website चालू रहने दें। दूसरे terminal में temporary Cloudflare Quick Tunnel
शुरू करें:

Keep the website running. In a second terminal, start a temporary Cloudflare
Quick Tunnel:

```sh
docker run --rm --network container:pathshala-valentine \
  cloudflare/cloudflared:latest tunnel --no-autoupdate \
  --url http://127.0.0.1:8080
```

Cloudflare terminal में दिया गया `https://...trycloudflare.com` URL WhatsApp
पर share किया जा सकता है।

The `https://...trycloudflare.com` URL printed by Cloudflare can be shared on
WhatsApp.

Quick Tunnel link temporary है और expire हो सकता है। यह website और tunnel
चालू रहने तक काम करता है। Public link वाला कोई भी व्यक्ति page देख सकता है।
स्थायी link के लिए static hosting service पर deploy करें।

Quick Tunnel links are temporary and may expire. They work only while the
website and tunnel are running. Anyone with the public link can view the page.
For a permanent link, deploy the site to a static hosting service.

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
