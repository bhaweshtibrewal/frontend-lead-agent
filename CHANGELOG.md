# Changelog

All notable changes to Frontend lead are listed here. Versions follow semantic versioning.

## v0.5.3

- Fixed: `parity.mjs` did not list a changed currency, percent or plus sign: "$49" and "€49" counted as the same words, also "20%" and "20".

## v0.5.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.1

- The page has a new title: "Frontend Lead: ship the page you approved, not one like it". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New: `scripts/parity.mjs` compares an approved page with the built one, section by section, at 1440 and 390 px. It writes one
  page with both pictures and the difference, and lists words, buttons, images and drawings that exist on one side only. It
  needs Playwright and says so when it is missing. A page that did not load is never a pass.
- New: a sample pair of pages, a worked example made with it and tests. The browser tests need Playwright and say when they are
  skipped.
- Changed: a founder with a coding agent is the default. Planning for a team moved to the references.
- Fixed: the card template had a note for the author inside the card itself.
- `SKILL.md` is shorter and gives a first result before it asks.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `frontend-lead-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
