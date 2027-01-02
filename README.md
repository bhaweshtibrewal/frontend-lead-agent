<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Frontend Lead Agent: See where the built page differs from the design you approved, down to a lost sentence. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Frontend Lead: ship the page you approved, not one like it

AI agent skill for any AI assistant or agent.

<h3>See where the built page differs from the design you approved, down to a lost sentence.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/frontend-lead-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the worked example: the coding agent reports that the page matches. The comparison finds two lost sentences, a lost drawing and sideways scroll on a phone." width="100%"></picture></p>

</div>

**Frontend Lead Agent** is a free, open-source AI agent skill. It compares the page you approved with the page that was built and names what is missing in each section. It also plans frontend work into small task cards and reviews branches against a written checklist. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Words count more than pixels</h3>

<img align="right" src="assets/row-1.svg" alt="Words count more than pixels: quoted from the worked example" width="470">

A picture comparison alone would have let this pass.

<br clear="all">

<h3>Each finding becomes a task card</h3>

<img align="right" src="assets/row-2.svg" alt="Each finding becomes a task card: quoted from the worked example" width="470">

The card says what to change, where and when it is done.

<br clear="all">

<h3>A budget the review enforces</h3>

<img align="right" src="assets/row-3.svg" alt="A budget the review enforces: quoted from the worked example" width="470">

A date library that pushes a route past its size budget is caught before the merge.

<br clear="all">

<h3>Open questions go to the owner</h3>

<img align="right" src="assets/row-4.svg" alt="Open questions go to the owner: quoted from the worked example" width="470">

It asks the owner what it cannot know instead of guessing and shows which card waits.

<br clear="all">

**What it won't do:** building the screens (use the [App Frontend Engineer Agent](https://github.com/bhaweshtibrewal/app-frontend-engineer-agent)) or the visual defect check itself (use the [Design QA Reviewer Agent](https://github.com/bhaweshtibrewal/design-qa-reviewer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

1. **Approved against built.** `parity.mjs` matches the sections, compares pictures at 1440 and 390 px and lists what was lost or
   added.
2. **Fixes as cards.** Each difference becomes a small task with a result anyone can check.
3. **Cards for a coding agent.** Files it may change, words copied in, when to stop and ask.
4. **A verdict on a branch.** At most seven findings with file and line, then approve, approve with fixes or send back.
5. **A performance block.** Size before and after, new packages, pictures and layout that jumps.
6. **A consistency sweep.** Colours, sizes and icons outside the system, turned into cards.
7. **With other people.** Cards split by owner, for when you are more than one.

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/frontend-lead-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only frontend-lead-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you point at, before any question. Then the skill reads `.crew/profile.md` (shared by every
crew member) and `.crew/frontend-lead-agent.md` if they exist, asks at most 3 short questions with defaults and offers to save the
answers. Say "skip" to use the defaults or "reconfigure" later. It never stores a secret (only the name of an environment
variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/frontend-lead-agent/SKILL.md`, one script with a sample and reference files that load only when a
   step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It gives a first result, then asks only for what is missing.
4. The script runs on Node with your own Playwright. It opens the two pages you name and nothing else. No account.

## Rules it follows

From `SKILL.md`, word for word:

- Every finding names the file and line or the section, and says how to fix it.
- Contrast and pixels are measured, not judged by eye.
- The one who built it does not approve it alone. You compare, the founder looks.
- Never invent facts, numbers or quotes. Not checked is said as "not checked".

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Split this design change into tasks for the app, site and UI engineers."
- "Review this frontend branch before it merges."
- "The live page does not look like the approved prototype. Find what drifted."
- "Run a design consistency sweep across the app."
- "Write the frontend half of the release notes and merge checklist."

## Example prompts

```text
Here is the approved dark and light theme spec in docs/design.md. Split the work into task cards for the app,
site and UI engineers so no two cards touch the same file.
```

```text
Review the branch feature/settings-redesign against card FE-12. Run the checks, record the route bundle size before and after and give me a verdict.
```

```text
The live pricing page does not match the prototype at /prototype/pricing. Run a parity review and plan the fixes.
```

</details>

<details>
<summary><b>What it does not do</b></summary>

## What the script does not do

`parity.mjs` needs Playwright in your project and tells you how to add it. It does not see pages behind a sign-in, hover and open states,
what happens after a click and motion while it runs. To repeat the worked example, run this inside `skills/frontend-lead-agent/`:

```bash
node scripts/parity.mjs scripts/sample/approved.html scripts/sample/built.html
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Frontend Lead Agent is one folder in the open Agent Skills format (`skills/frontend-lead-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/frontend-lead-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install frontend-lead-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/frontend-lead-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only frontend-lead-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/frontend-lead-agent
mkdir -p ~/.agents/skills && cp -R frontend-lead-agent/skills/frontend-lead-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Frontend Lead Agent?

Frontend Lead Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It plans frontend work into small task cards, reviews frontend branches against a written checklist and runs side-by-side parity reviews when a design is ported to code.

### Does Frontend Lead Agent work with my AI assistant?

Yes. Frontend Lead Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Frontend Lead Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Frontend Lead Agent installed?

Run `npx skills add bhaweshtibrewal/frontend-lead-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Frontend Lead Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install frontend-lead-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/frontend-lead-agent
/plugin install frontend-lead-agent@frontend-lead-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/frontend-lead-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/frontend-lead-agent
cp -R frontend-lead-agent/skills/frontend-lead-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/frontend-lead-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/frontend-lead-agent/SKILL.md          the workflow (Agent Skills format)
skills/frontend-lead-agent/references/       playbooks, templates and checklists
skills/frontend-lead-agent/scripts/   the comparison script and two sample pages
tests/                            tests (python3 tests/run_all.py, needs Node, browser tests need Playwright)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # needs Node. Browser tests run when PLAYWRIGHT_DIR names a folder with Playwright
pip install skills-ref && agentskills validate skills/frontend-lead-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/frontend-lead-agent/issues/new?template=agent-got-it-wrong.yml&agent=Frontend%20Lead%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/frontend-lead-agent/edit/main/skills/frontend-lead-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Frontend Lead Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
