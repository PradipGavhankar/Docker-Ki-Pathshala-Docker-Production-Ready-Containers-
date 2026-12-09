# Datadog Complete Learning Repository — Creation Prompt

Act as a senior observability engineer, Datadog platform administrator, and
technical educator. Create a complete, practical Datadog learning repository
for beginners through advanced practitioners.

## Goal

Build a structured course that teaches learners to use, administer, secure,
integrate, and operate Datadog in real-world environments. Follow the
numbered, progressive learning-directory style of my Docker learning
repository, but create the Datadog learning materials in a separate Datadog
repository or target directory.

Use my Docker repository only as a read-only reference for its organization
and learning style. Do not edit, commit to, or push Datadog learning materials
to the Docker reference repository.

## Work process

1. Inspect the target repository before making changes. Identify its existing
   conventions, content, and user changes.
2. If the Docker reference repository is available, inspect its directory
   structure and `Snaps` folder read-only.
3. Check current official Datadog documentation before stating product
   behavior. Prefer official Datadog sources and link to them in lessons.
4. Create the complete directory and file structure and populate it with
   useful, accurate material. Do not stop after proposing a plan. Do not
   create empty placeholders.
5. Preserve existing work. Inspect and integrate existing files rather than
   overwriting or deleting them.
6. Ask a focused question only if an important decision is genuinely blocked;
   otherwise proceed using sensible defaults.

## Suggested learning path

Adapt names to match the target repository’s conventions, keeping the
numbering consistent and the learning order clear:

- `README.md` — course overview, prerequisites, setup, navigation, study plan
- `00-Introduction-to-Observability`
- `01-Datadog-Platform-and-Account-Setup`
- `02-Datadog-Agent-and-Integrations`
- `03-Metrics-Tags-and-Cardinality`
- `04-Dashboards-Notebooks-and-Visualization`
- `05-Monitors-Alerting-and-Events`
- `06-Logs-Collection-and-Processing`
- `07-APM-Traces-and-Service-Maps`
- `08-SLOs-Incident-Management-and-On-Call`
- `09-Infrastructure-Cloud-and-Kubernetes-Monitoring`
- `10-RUM-Synthetics-and-User-Experience`
- `11-Security-CI-Visibility-and-Continuous-Testing`
- `12-OpenTelemetry-APIs-and-Integrations`
- `13-Automation-Terraform-and-Datadog-as-Code`
- `14-RBAC-Access-Control-and-Governance`
- `15-Cost-Management-and-Production-Playbook`
- `16-Troubleshooting-and-Operational-Patterns`
- `17-Hands-on-Projects`
- `18-Interview-Questions-and-Answers`
- `Glossary`
- `Snaps`
- `Templates` or `Resources` if useful

Use descriptive filenames. Include a README in each major module explaining its
objectives and lesson order. Do not create empty directories or filler files.

## Required subject matter

### 1. Observability foundations

Explain observability, telemetry, metrics, logs, traces, events, service
health, and the relationship between monitoring and observability. Introduce
useful operational practices such as the RED and USE methods, golden signals,
and service-level objectives.

Explain when each signal is useful and how to correlate signals during
troubleshooting. Clearly distinguish general observability principles from
Datadog-specific product behavior.

### 2. Datadog platform and Agent

Teach Datadog’s major platform concepts, organizations, sites/regions,
environments, hosts, services, integrations, and data flow.

Explain the Datadog Agent’s purpose, deployment options, configuration,
checks, tags, health, upgrades, and troubleshooting. Cover common installation
patterns for hosts and containers, while marking operating-system and
version-specific instructions.

Never place real API keys, application keys, credentials, or customer data in
examples. Use placeholders and teach safe secret handling.

### 3. Metrics, tags, and cardinality

Cover metric types and metric submission, tag design, host and service
identity, metric queries, aggregations, rollups, percentiles, and timeseries
visualization.

Explain cardinality and its impact on cost, query behavior, and usability.
Teach practical ways to design tags and identify high-cardinality risks.
Do not claim undocumented details about Datadog’s internal storage or
aggregation implementation.

### 4. Dashboards, notebooks, and visualization

Teach how to build useful dashboards and notebooks for services, teams, and
operational workflows. Cover widgets, queries, template variables, sharing,
permissions, and dashboard maintenance where supported.

Include examples of effective and ineffective visualizations and explain how
to avoid noisy or misleading dashboards.

### 5. Monitors, alerting, and events

Explain monitor types, queries, thresholds, evaluation windows, notification
routing, alert grouping, recovery conditions, and monitor maintenance.
Cover events and how they can add context to investigations.

Teach alert design that is actionable and reduces noise. Explain relevant
plan, product, or version limitations. Do not make live monitors or send
notifications to external systems.

### 6. Logs

Cover log collection, parsing, pipelines, processors, remappers, facets,
attributes, indexes, retention, archives, rehydration, and log-based metrics
where applicable.

Explain how to troubleshoot missing, malformed, duplicated, or unexpectedly
expensive logs. Clearly identify plan-dependent capabilities and avoid
presenting illustrative pipeline examples as guaranteed internal processing
behavior.

### 7. APM, tracing, and service maps

Teach distributed tracing, spans, traces, services, resources, errors,
latency, instrumentation, service maps, trace correlation with logs and
metrics, and common debugging workflows.

Explain sampling and trace-volume tradeoffs conceptually. Clearly mark
language, framework, Agent, and product-version differences. Do not claim
knowledge of proprietary sampling or trace-processing internals beyond
official documentation.

### 8. SLOs and incident workflows

Cover service-level indicators, service-level objectives, error budgets,
burn-rate alerting, incident response, ownership, escalation, and post-incident
learning.

Use worked examples to show how to select indicators and reason about
thresholds. Distinguish general SRE practices from features available in
specific Datadog products or plans.

### 9. Infrastructure, cloud, and Kubernetes

Cover host and infrastructure monitoring, cloud integrations, containers,
Kubernetes, workloads, clusters, orchestrator metadata, and infrastructure
dashboards.

Include safe conceptual labs for AWS, Azure, GCP, or Kubernetes where
appropriate. Clearly identify prerequisites, permissions, plan limitations,
and potential cloud costs. Never deploy resources or change an external
environment without explicit user authorization.

### 10. RUM, synthetics, security, and CI visibility

Introduce Real User Monitoring, synthetic tests, user-experience analysis,
CI visibility, continuous testing, security monitoring, and Cloud SIEM where
applicable.

Clearly label product/plan requirements and distinguish Datadog features
from general concepts. Use synthetic or fictitious data where live systems
are unavailable.

### 11. APIs, OpenTelemetry, integrations, and automation

Teach Datadog API and client-library fundamentals, authentication, permissions,
pagination, request and response structure, error handling, rate limits, and
safe automation.

Cover OpenTelemetry concepts and how it can integrate with Datadog. Include
Terraform or other infrastructure-as-code examples for Datadog resources where
appropriate. Explain validation and cleanup, and use only placeholder
credentials.

All examples that could modify a Datadog organization must be clearly labeled
as examples. Do not run them against a live organization or external system.

### 12. RBAC, access control, and governance

Explain users, teams, roles, permissions, service accounts, API keys,
application keys, SSO, SCIM, auditability, and least privilege where
supported.

Clearly distinguish Datadog’s actual access-control model from generic RBAC
terminology. Note plan, organization, and product differences. Include
permission troubleshooting scenarios and a practical access-control lab using
fictitious users and resources.

### 13. Cost and production readiness

Teach practical cost-awareness for metrics, logs, traces, synthetics, and
other telemetry. Explain cardinality, retention, ingestion, indexing, sampling,
and usage monitoring at a conceptual and operational level.

Identify product-specific billing details as subject to change and link to
current official documentation. Include production-readiness practices for
ownership, naming, tagging, access control, alert quality, retention, and
change management.

## Datadog-relevant algorithms and logical reasoning

Datadog is not an algorithms course. Teach algorithms and decision logic
relevant to observability engineering, administration, and integrations.
Include pseudocode, diagrams where useful, worked examples, assumptions, and
edge cases for:

- Choosing and aggregating signals for a service-health view
- Designing tag dimensions while controlling cardinality
- Reasoning through monitor thresholds, windows, and alert conditions
- Calculating SLO compliance, error budgets, and burn rates
- Correlating metrics, logs, traces, and events during an investigation
- Processing paginated API results safely and handling retries/errors
- Designing log-processing or trace-sampling strategies conceptually
- Prioritizing and validating telemetry during a migration or rollout

Clearly label generic examples and illustrative algorithms. Do not represent
them as Datadog’s proprietary implementation.

## Screenshots and diagrams (“Snaps”)

Make the learning repository visual and easy to follow. Treat `Snaps` as a
maintained visual-learning library, not a folder of unrelated images.

- Organize visuals into descriptive subfolders by learning module (for
  example, `Snaps/02-Agent/`, `Snaps/05-Monitors/`, and `Snaps/07-APM/`).
- Plan at least one useful visual for every major module. Prefer a real,
  relevant screenshot when an authorized Datadog environment is available;
  otherwise create an original explanatory diagram, flowchart, or chart from
  synthetic data.
- Prioritize visuals that teach something: telemetry flow, Agent architecture,
  tag/cardinality design, dashboard anatomy, monitor evaluation, log pipeline,
  trace-to-log correlation, SLO/error-budget calculation, Kubernetes
  observability, API pagination, Terraform workflow, and access-control
  relationships.
- Use screenshots only when supplied by me or captured from an authorized
  Datadog demo environment. Do not invent screenshots, copy screenshots from
  unrelated sources, or present a mockup or diagram as real Datadog UI.
- Never access or modify an external Datadog organization to obtain visuals.
  Use synthetic, fictitious, or sanitized data. Remove or obscure API keys,
  account identifiers, hostnames, email addresses, customer data, and other
  sensitive details before saving a screenshot.
- For each visual, use a descriptive filename and provide a caption, useful
  alt text, source/type (actual UI screenshot, original diagram, or synthetic
  chart), and a reference from the relevant lesson. For actual UI screenshots,
  also note the product area and capture date when known.
- Keep diagrams legible, with consistent colors, labels, and typography.
  Use Mermaid or another text-based diagram format when practical so diagrams
  remain editable and reviewable. Do not use decorative visuals that add no
  learning value.
- Add `Snaps/README.md` as a visual index. Include a table mapping each
  module to its visual, purpose, source/type, and status (available or still
  needs authorized capture).
- Add a screenshot-capture checklist for any real UI views that cannot be
  captured. Specify the exact screen or workflow, what it should demonstrate,
  safe sample data to use, and the intended file path. Do not leave broken
  image links; link to the checklist until the image exists.

## Hands-on projects

Create progressively challenging projects. At minimum include:

1. A local observability sandbox using synthetic telemetry
2. A host or container monitoring setup with an Agent and safe tags
3. A service dashboard with actionable monitors
4. A logs-to-traces troubleshooting exercise using sample data
5. An SLO and burn-rate alerting design exercise
6. A Kubernetes or cloud observability architecture lab, with a no-cost
   conceptual alternative
7. A read-only API inventory or reporting exercise
8. A Terraform-managed Datadog configuration example with plan/apply and
   cleanup clearly explained

Every lab must state prerequisites, steps, expected results, cleanup
instructions, troubleshooting tips, and any cost or plan requirements. Use
synthetic or fictitious data. Never require learners to expose secrets or
modify a production system.

## Interview preparation

Create original interview material for beginner, intermediate, advanced,
SRE/observability engineer, administrator, and developer roles. Include:

- Conceptual and scenario-based questions
- Metrics, logs, traces, cardinality, and alerting questions
- SLO, incident response, and troubleshooting questions
- Agent, Kubernetes, cloud, API, Terraform, and OpenTelemetry questions
- RBAC, security, governance, and cost-awareness questions
- Strong sample answers with reasoning, not just definitions
- Follow-up questions that probe understanding
- Practical exercises and a scoring rubric
- Common misconceptions

Do not claim that questions came from a particular employer or interview.

## Lesson format

Use this structure where appropriate:

1. Learning objectives
2. Prerequisites
3. Concepts and terminology
4. Step-by-step instructions
5. Example, diagram, or screenshot
6. Hands-on exercise
7. Expected result
8. Troubleshooting and common mistakes
9. Knowledge-check questions with answers
10. Further reading with verified official links

Write in clear English. If the Docker reference materials use English and
Hindi consistently, match that convention; otherwise do not mix languages
arbitrarily.

## Accuracy, safety, and documentation standards

- Verify product-specific statements against current official Datadog
  documentation and link to the relevant source.
- Clearly label product, plan, region, account, agent-version, and
  integration-specific differences.
- Do not invent UI labels, product behavior, API results, screenshots, pricing,
  or test outcomes.
- If a detail cannot be verified, say so and direct the learner to the
  documentation for their product version.
- Use relative links between repository files and images.
- Avoid duplicating explanations; link to the canonical lesson instead.
- Never include real credentials, API keys, personal data, or sensitive
  customer information.
- Do not access or modify a live Datadog organization or external system.
- Clearly disclose when an example could incur cloud or Datadog charges.

## Required author section in every Markdown file

Add the following section verbatim near the end of every `.md` file you
create or update, including the root README, module READMEs, lessons, project
guides, and interview materials:

```markdown
### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A4%BE%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
```

Do not omit the section from short Markdown files or replace it with a
different author format.

## GitHub publishing

After creating and validating the Datadog learning repository, publish the
finished changes to its intended GitHub repository:

1. Confirm the current repository, remote, and branch are the intended
   Datadog learning repository. Never push these changes to the Docker
   reference repository.
2. Review `git status` and the diff. Stage and commit only files created or
   changed for this Datadog learning project. Leave unrelated user changes
   untouched.
3. Push to the intended GitHub remote and branch. Never force-push, overwrite
   remote history, or push secrets or credentials.
4. If the GitHub remote, target branch, or required authentication is missing
   or unclear, do not guess or push elsewhere. Ask for the missing information.
5. Report the repository URL, branch, commit, and push result. If publishing
   fails, explain the error and state what remains to be done.

## Completion and validation

When finished:

1. Show the final directory tree.
2. Summarize the learning path, labs, and interview content created.
3. List screenshots that still need to be captured, if any.
4. Check and fix broken internal Markdown links and image paths.
5. Report Datadog details that vary by plan, account, region, integration, or
   version.
6. State what validation was performed and what could not be tested.
7. Confirm that the Docker reference repository was not changed.
8. Verify that every created or updated Markdown file contains the required
   author section.
9. Report the GitHub URL, branch, commit, and push result, or explain why
   publishing could not be completed.

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
