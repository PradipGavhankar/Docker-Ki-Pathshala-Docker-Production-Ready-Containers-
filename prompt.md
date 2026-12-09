Just like this repository, I want to Create Repor for complete learning for "Confulence", kindly provide me complete prommt for this lind of learning directory and file creation. recheck prompt algoriths snaps and rbrty concepts and interview related inforamtion should be cover.
Act as a senior technical educator, Atlassian Confluence administrator, and
documentation engineer. Create a complete, practical learning repository for
Atlassian Confluence, from beginner to advanced level.

## Goal

Build a structured course that teaches learners to use, administer, govern, and
integrate Confluence. Follow the numbered, progressive learning-directory
style of my Docker learning repository, but create the Confluence content in
the current Confluence repository or target directory—not inside or over the
Docker repository.

Use the Docker repository only as a read-only reference for its organization
and learning style. Its example project README is:
`13-Docker-Projects/00-Project/README.md`

## Work process

1. Inspect the target repository before making changes. Identify its existing
   conventions, content, and any user changes.
2. If the Docker reference repository is available, inspect its directory
   structure and `Snaps` folder read-only. Do not edit it.
3. Check current official Atlassian documentation before stating product
   behavior. Prefer official Atlassian sources and include links in lessons.
4. Create the complete directory and file structure, and populate it with
   useful, accurate learning content. Do not stop after proposing a plan or
   create empty placeholder files.
5. Preserve existing work. Do not overwrite or delete existing files without
   first inspecting and integrating them.
6. If a substantial requirement is genuinely ambiguous or blocked, ask one
   focused question before making an irreversible choice. Otherwise proceed
   using sensible defaults.

## Suggested learning path

Adapt names to match the target repository’s conventions, but keep the
numbering consistent and the learning order clear:

- `README.md` — course overview, prerequisites, setup, navigation, study plan
- `00-Introduction`
- `01-Setup-and-Confluence-Basics`
- `02-Sites-Spaces-and-Permissions`
- `03-Pages-Blogs-and-Content-Tree`
- `04-Editing-Templates-and-Page-Design`
- `05-Labels-Macros-and-Content-Organization`
- `06-Search-and-Information-Architecture`
- `07-Collaboration-Comments-and-Notifications`
- `08-Workflows-Approvals-and-Automation`
- `09-RBAC-and-Access-Control`
- `10-Jira-and-Other-Integrations`
- `11-Administration-Governance-and-Auditing`
- `12-REST-API-and-Developer-Concepts`
- `13-Backup-Migration-and-Troubleshooting`
- `14-Security-and-Production-Playbook`
- `15-Hands-on-Projects`
- `16-Interview-Questions-and-Answers`
- `Glossary`
- `Snaps`
- `Templates` or `Resources` if useful

Use descriptive filenames and include a README in each major module explaining
its objectives and lesson order. Do not create empty directories or filler
files.

## Required subject matter

### 1. Confluence foundations and everyday use

Teach the interface and core concepts, including sites, spaces, pages, blogs,
page trees, editing and publishing, drafts, versions, page history, comments,
mentions, notifications, labels, search, templates, macros, and attachments.

Explain how to organize content so it is findable, maintainable, and useful to
its intended audience. Include practical examples and common mistakes.

### 2. Spaces, permissions, and RBAC

Explain users, groups, space permissions, page restrictions, global
permissions, and least-privilege access. Show how to diagnose access problems
with realistic scenarios and a hands-on permissions lab.

Be precise: distinguish generic RBAC concepts from Confluence’s actual
permission model. Do not imply that every Confluence permission maps directly
to a traditional role. Explain inheritance and access behavior only as
supported by the relevant product version.

### 3. Confluence-relevant algorithms and logical reasoning

Confluence is not an algorithms course. Cover algorithms and decision logic
that help learners operate, administer, or integrate Confluence. Include
pseudocode, diagrams where useful, worked examples, assumptions, and edge
cases for:

- Traversing a page or content tree
- Reasoning about effective access and page restrictions
- Planning a content discovery and search strategy, without claiming knowledge
  of proprietary search internals
- Evaluating automation conditions, branches, and actions
- Paginating and processing REST API results safely
- Planning a content migration and validating the migrated content

Label illustrative or generic algorithms clearly. Do not present them as
Atlassian’s internal implementation.

### 4. Screenshots and diagrams (“Snaps”)

Organize screenshots and diagrams under `Snaps`, preferably by module. Give
each image a useful filename and include a caption, alt text, and a reference
from the lesson that uses it.

Use only screenshots supplied by me or captured from an authorized
Confluence environment. Do not invent screenshots or misrepresent mockups as
the real product UI. Do not access or modify any external Confluence site.

If screenshots cannot be captured, add a clearly labeled screenshot-capture
checklist describing what screen is needed, what it should demonstrate, and
where it belongs. Do not leave broken image links.

### 5. Automation, workflows, and governance

Cover documentation workflows, review and approval patterns, ownership,
content lifecycle, auditing, and automation. Clearly mark features that vary
by Confluence edition, plan, or version. Provide alternatives when a lab
requires a paid or unavailable feature.

### 6. Jira, integrations, and REST API

Explain practical Jira and other integration use cases, with Cloud/Data Center
differences clearly identified.

Teach REST API fundamentals, including authentication choices, permissions,
request and response structure, pagination, errors, and applicable rate-limit
considerations. Use safe examples with placeholder URLs and credentials. Never
include real tokens, secrets, or personal data. Do not make live changes to
external systems.

### 7. Administration, security, migration, and troubleshooting

Cover administration and governance practices, backup and migration planning,
validation, common failure modes, and troubleshooting methods. Explain
security principles and safe handling of content and credentials. Clearly
distinguish general recommendations from behavior guaranteed by the product.

### 8. Hands-on projects

Create progressively challenging, guided projects. At minimum include:

1. A personal knowledge base
2. A team space with a useful page tree and templates
3. A permission-managed engineering or HR space using fictitious data
4. Jira-linked project documentation and decision records
5. A documentation review and governance workflow
6. A read-only API content inventory or reporting exercise

Every lab or project must state its prerequisites, steps, expected result,
cleanup instructions, and troubleshooting tips. Use fictitious sample data.
Do not require paid features without clearly identifying the requirement and
offering a conceptual or no-cost alternative where possible.

### 9. Interview preparation

Create original interview material for beginner, intermediate, advanced,
administrator, and developer roles. Include:

- Conceptual and scenario-based questions
- Permissions, RBAC, and troubleshooting questions
- Cloud versus Data Center questions
- API, migration, governance, and integration questions
- Strong sample answers with reasoning
- Follow-up questions that probe understanding
- Practical exercises and a scoring rubric
- Common misconceptions

Do not claim that questions came from a particular employer or interview.

## Lesson format

Use this format where it suits the lesson:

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

Keep explanations clear, practical, and appropriate for the learner’s level.
If the Docker reference content uses English and Hindi consistently, match
that bilingual convention; otherwise write in clear English without
unnecessary language mixing.

## Accuracy and documentation standards

- Clearly label Confluence Cloud and Data Center differences throughout.
- Identify features that depend on plan, edition, or version.
- Verify product-specific statements against current official Atlassian
  documentation and link to the relevant source.
- Do not invent product behavior, UI labels, screenshots, API results, or
  test outcomes.
- If a detail cannot be verified, say so and explain what the learner should
  check in the documentation for their version.
- Use relative links between repository files and images.
- Avoid duplicating explanations; link to the canonical lesson instead.
- Never include secrets, real user data, or sensitive company information.
- Do not publish content to Confluence, modify a live site, or perform
  unrelated external actions.

## Required author section in every README

Add the following author section verbatim to every `README.md` file you create
or update, including the repository root README and every module or project
README. Place it near the end of each README, before any references section if
one exists:

```markdown
### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A4%BE%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
```

Do not omit this section from short README files or replace it with a different
author format.

## GitHub publishing

After creating and validating the Confluence learning repository, publish the
finished changes to its GitHub repository:

1. Confirm the current repository, Git remote, and branch are the intended
   Confluence learning repository. Never push these changes to the Docker
   reference repository.
2. Review `git status` and the diff. Stage and commit only files created or
   changed for this Confluence learning project; leave unrelated user changes
   untouched.
3. Push the commit to the intended GitHub remote and branch. Do not force-push,
   overwrite remote history, or push secrets or credentials.
4. If the GitHub remote, target branch, or required authentication is missing
   or unclear, do not guess or push elsewhere. Report the blocker and ask for
   the missing information.
5. Report the repository URL, branch, commit, and push result. If publishing
   fails, explain the error and state what remains to be done.

## Completion and validation

When finished:

1. Show the final directory tree.
2. Summarize the learning path, labs, and interview material created.
3. List screenshots that still need to be captured, if any.
4. Check and fix broken internal Markdown links and image paths.
5. Report product details that vary by Cloud/Data Center, plan, or version.
6. State what validation was performed and what could not be tested.
7. Confirm that the Docker reference repository was not changed.
8. Verify that every created or updated `README.md` contains the required
   author section.
9. Report the GitHub URL, branch, commit, and push result, or explain why
   publishing could not be completed.

### 📌 Author
[](https://github.com/PradipGavhankar/Apna-DevOps-Roadmap-Terraform-se-Ansible-tak/blob/main/02-Terraform-PreRequisites-Basics-%E0%A4%9F%E0%A5%87%E0%A4%B0%E0%A5%87%E0%A4%AB%E0%A5%89%E0%A4%B0%E0%A5%8D%E0%A4%AE-%E0%A4%AC%E0%A5%87%E0%A4%B8%E0%A4%BF%E0%A4%95%E0%A5%8D%E0%A4%B8/README.md#-author)
**Pradip Gavhankar**
*DevOps | Cloud | DevSecOps | FinOps Learning Journey*
