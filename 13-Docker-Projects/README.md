# 13 — Docker hands-on projects

Projects को इसी क्रम में करें। हर project में README को implementation brief
और checklist की तरह उपयोग करें। Real credentials, customer data या public
production endpoints का उपयोग न करें.

**Professional English:** These projects turn the roadmap into practical
container workflows, progressing from a local static site to multi-service
design and controlled image delivery.

**पहली बार सीख रहे हैं?** पहले Project 01 करें। हर project छोटे steps में है;
किसी command का मतलब समझ न आए तो आगे बढ़ने से पहले उस module का concept पढ़ें.

| क्रम | Project | मुख्य concepts |
|---|---|---|
| 01 | [Containerized static site](./01-static-site/README.md) | Dockerfile, COPY, build context, port publishing |
| 02 | [Persistent counter API](./02-persistent-counter-api/README.md) | Python app, non-root image, Compose, health, named volume |
| 03 | [Multi-service application design](./03-multi-service-application/README.md) | API + database, DNS, secrets, readiness, backup |
| 04 | [Secure image delivery pipeline](./04-secure-delivery-pipeline/README.md) | CI, tests, BuildKit, scan, registry and digest |

## Project completion standard

हर project में:

1. `docker compose config` या build command से configuration validate करें.
2. App चलाकर expected endpoint/behavior verify करें.
3. Container logs, health, mounts, network और image inspect करें.
4. Failure case का परीक्षण करें (उदाहरण: app बंद, गलत port, service restart).
5. Secret/image/port exposure की समीक्षा करें.
6. Cleanup से पहले persistent data का प्रभाव समझें और अपना lab साफ करें.

### आगे का capstone

अपने किसी छोटे application को multi-stage Dockerfile और Compose development
stack से package करें। CI में tests, image build और scan चलाएँ; release artifact
को digest से पहचानें। Deployment का दावा तभी करें जब आपके पास rollback,
monitoring, data recovery और access-control plan भी हो.
