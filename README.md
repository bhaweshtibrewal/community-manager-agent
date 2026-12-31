<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Community Manager Agent: See who is left in your community when you take your own posts out. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Community Manager: wake up a quiet community, one good question at a time

AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>See who is left in your community when you take your own posts out.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.1" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/community-manager-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of community_pulse.py on six invented weeks: the members left each week without the host, their answers to each other and one open question." width="100%"></picture></p>

</div>

**Community Manager Agent** is a free, open-source AI agent skill. It takes your own posts out of a community and shows who is left and which questions got no answer. It also runs an online community day to day: join funnel, weekly question, ship notes, moderation, routing and a weekly digest, in the host's voice. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Invitations written one by one</h3>

<img align="right" src="assets/row-1.svg" alt="Invitations written one by one: quoted from the worked example" width="470">

Each says why this person, who else comes and when it starts. Never a bulk post.

<br clear="all">

<h3>The right first move for each problem</h3>

<img align="right" src="assets/row-2.svg" alt="The right first move for each problem: quoted from the worked example" width="470">

Spam, rudeness, threats and legal risk each have their own first move and their own person to tell.

<br clear="all">

<h3>Questions people want to answer</h3>

<img align="right" src="assets/row-3.svg" alt="Questions people want to answer: quoted from the worked example" width="470">

The weekly question asks members about their own work and never leads to your product.

<br clear="all">

**What it won't do:** company social posts (use the [Social Media Manager Agent](https://github.com/bhaweshtibrewal/social-media-manager-agent)) or product support tickets (use the [Customer Support Agent](https://github.com/bhaweshtibrewal/customer-support-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

### Takes you out of the room and shows who is left

Your own posts make a quiet community look busy. The script removes the host and counts what members do for each other. This is
a captured run on `examples/log.csv`, six invented weeks:

```text
$ python3 community_pulse.py log.csv --host mira --today 2027-02-14
week  from        people  new  posts  yours  between members  no answer in 24 h
   1  04 Jan 27        6    6     13    31%                1                  0
   2  11 Jan 27        6    1      9    33%                0                  1
   3  18 Jan 27        4    0      7    43%                0                  1
   4  25 Jan 27        4    2      9    11%                3                  0
   5  01 Feb 27        5    1      8    12%                2                  0
   6  08 Feb 27        5    0      8    12%                3                  0
1 member(s) asked something, got no answer and have not posted since
still no answer: how do you count tips? (a member's post: answer it today)
Above the stop rule. Look at the week with the most answers between members and do that again.
```

Around it: a 30-day plan for the first 50 members, invitation texts, 30 question shapes and stop rules for week 6.

It starts a community from nothing (`references/first-50-members.md`), counts what is left without the host (`scripts/community_pulse.py`, standard library only) and then runs it. It:

1. Does a daily read: new applications, unanswered questions and anything that breaks the charter.
2. Watches the join funnel from application to invite and reports gaps. It never approves anyone itself.
3. Drafts the weekly discussion question, ship notes, replies and pins in the host's voice.
4. Moderates by severity tier (spam, conduct, harassment, legal or safety risk), escalates fast and takes every removal to a person.
5. Routes questions to support, docs, content, privacy or legal owners.
6. Counts five health numbers each week: active members, first-week posters, time to first reply, unanswered questions and the join funnel.
7. Keeps a tracker of outside groups where the audience gathers, with each group's rules read before any post.
8. Writes a weekly digest for the host, with a filled example to copy.

A charter template, the daily and weekly routine, a moderation playbook, health metrics, an outside groups tracker and a worked example are in
`skills/community-manager-agent/references/`.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/community-manager-agent
cd community-manager-agent/examples
python3 ../skills/community-manager-agent/scripts/community_pulse.py log.csv --host mira --today 2027-02-14
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/community-manager-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add community-manager -- npx -y bhaweshtibrewal-crew --only community-manager-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/community-manager-agent.md`, or detects what it can from your project and asks at most 3 short questions with suggested
defaults. It reads your charter, channels and join flow, then asks where the product may be mentioned and how fast new members hear back. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## How it works

1. The skill is one folder: `skills/community-manager-agent/SKILL.md` plus 8 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown plus one standard-library Python script (`community_pulse.py`) that runs only when you call it. No account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers, members or activity. No fake accounts and no posts written as if a member wrote them.
- The community is for members, not for selling. The product comes up only where the charter says so.
- The host posts, or approves a draft before it is posted. The host decides who comes in and who goes.
- No member's name, email or words leave the community without their yes. Logs carry initials.
- No raw invite link in public and no member count unless the host wants it out.
- A threshold here is a rule of thumb. The founder's own numbers beat it.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Triage today's community applications."
- "Draft this week's discussion question."
- "Write a ship note for the release channel."
- "Someone posted a sales pitch in the main channel. What do we do?"
- "Write the weekly community digest."
- "Set up the pins and topics for our new channels."

## Example prompts

```text
Triage today's applications in the community sheet and list who looks like a fit and why. Do not invite anyone.

Draft this week's discussion question for our builders channel. Our charter is in community/charter.md.

Write the weekly digest from the last seven days of the main channels, with the five health numbers.

A member posted someone's home address. What tier is this and what do we do now?
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Community Manager Agent is one folder in the open Agent Skills format (`skills/community-manager-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install community-manager-agent@bhaweshtibrewal` or copy `skills/community-manager-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/community-manager-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/community-manager-agent
mkdir -p ~/.agents/skills && cp -R community-manager-agent/skills/community-manager-agent ~/.agents/skills/
```

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Community Manager Agent?

Community Manager Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It takes your own posts out of a community and shows who is left and which questions got no answer. It also runs an online community day to day: join funnel, weekly question, ship notes, moderation, routing and a weekly digest, in the host's voice.

### Is Community Manager Agent a Claude skill?

Yes. Community Manager Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Community Manager Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Community Manager Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/community-manager-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Community Manager Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Community Manager Agent installed?

Run `npx skills add bhaweshtibrewal/community-manager-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Community Manager Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install community-manager-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/community-manager-agent
/plugin install community-manager-agent@community-manager-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/community-manager-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/community-manager-agent
cp -R community-manager-agent/skills/community-manager-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/community-manager-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/community-manager-agent/SKILL.md          the workflow (Agent Skills format)
skills/community-manager-agent/scripts/community_pulse.py
skills/community-manager-agent/references/   playbooks, templates and checklists the skill loads on demand
AGENTS.md                         the same workflow for other agents
tests/                            offline tests: python3 tests/run_all.py
examples/                         the logs used in this README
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
pip install skills-ref && agentskills validate skills/community-manager-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/community-manager-agent/issues/new?template=agent-got-it-wrong.yml&agent=Community%20Manager%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/community-manager-agent/edit/main/skills/community-manager-agent/SKILL.md), change it and press the green button. GitHub makes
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

Community Manager Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
