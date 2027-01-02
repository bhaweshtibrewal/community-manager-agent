# Changelog

All notable changes to Community Manager Agent are listed here. Versions follow semantic versioning.

## v0.5.3

- Fixed: with two names after `--host` a reply from one host to the other counted as an answer, so a post that no member answered
  was missing from the list.
- Fixed: when one of two names after `--host` was misspelled, that host was counted as a member without a word. The script names it now.

## v0.5.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.1

- The page has a new title: "Community Manager: wake up a quiet community, one good question at a time". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New `references/first-50-members.md`: the test before you open, four invitation texts, 30 days by day, what to do when nobody answers, 30 question shapes with an example each, stop rules and a closing text.
- New `scripts/community_pulse.py`: takes the host out of a log and shows, week by week, who is left, answers between members, questions with no answer in 24 hours and members who left after silence. It says when the stop rule is met.
- `SKILL.md` is shorter and starts from an empty or quiet room. Setup is optional.
- `tests/` and `examples/log.csv` are new. The worked example shows the script on six invented weeks.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- `references/whatsapp-and-sms.md`: the WhatsApp and SMS rules this job needs, from the official sources with the date they were read. The workflow links it.
- The skill description uses more of the words people say for this job, so an agent finds it for an everyday request.
- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `community-manager-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
