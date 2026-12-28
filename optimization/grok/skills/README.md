# Skills and instructions for agents

This folder collects skills and instruction templates used to make agents work more cheaply and more neatly. The goal is the same as the script collection: **save tokens while still guaranteeing high-quality output**.

The texts are generic: they contain no people's names, emails, agent identifiers or references to private projects. You can copy and adapt them.

## Contents

| Path | Type |
|---|---|
| `governance-autonoma-e-proattiva/SKILL.it.md` | Skill |
| `script-python-condivisi/SKILL.it.md` | Skill |
| `produzione-brano-ai/SKILL.it.md` | Skill |
| `checklist-uscita-distrokid/SKILL.it.md` | Skill |
| `ultra-human-mode/SKILL.it.md` | Skill |
| `agent-instructions/coordinatore.md` | Instruction template |
| `agent-instructions/agente-specialistico.md` | Instruction template |
| `agent-instructions/routing-modelli-free.md` | Instruction template |
| `agent-instructions/soglia-consumo-settimanale.md` | Instruction template |
| `agent-instructions/handoff-e-anti-sprawl.md` | Instruction template |
| `agent-instructions/riuso-script-cli.md` | Instruction template |

## How to install them in Grok Bot

1. Open the skill you need and read it: it is a Markdown file with an initial `name` and `description` block.
2. Create a skill in the agent with the same name and paste the file's content, or ask the agent to save it as a reusable skill.
3. For instruction templates, copy the text into the agent's instructions: the coordinator uses `coordinatore.md`, specialists use `agente-specialistico.md`, and the other files are added only when needed.
4. After importing, verify that the agent mentions the skill when the task matches its description, and correct one rule at a time if the behaviour is not as expected.

There is no proprietary format beyond Markdown. If your Grok Bot installation has a skill library, feed it each folder that contains a `SKILL.it.md` (or `SKILL.en.md` in English).

## How to adapt them to other agents

- **Cursor:** copy a skill into a project rule (for example under `.cursor/rules/`) or paste it into the agent's instructions. Keep the file name equal to the skill name.
- **Claude Code:** copy the skill folder where Claude Code reads project or user skills, keeping the `SKILL.it.md` (or `SKILL.en.md`) file. Instruction templates can live in `CLAUDE.md`.
- **OpenBot or a custom agent:** save the files in a skills or instructions folder read at startup. If the agent does not support skills, concatenate the relevant templates into the system prompt, without duplicating the same rules in several places.

In every case keep the safety constraints unchanged: no secrets in the text, no publishing without explicit ok, owner approval for payments, outbound sends and irreversible actions.

## Summary table

| Item | What it does | When to use it | Expected gain |
|---|---|---|---|
| `governance-autonoma-e-proattiva` | Defines autonomy, anti-sprawl, routine gates toward the coordinator, and the cases where the owner is needed. | When an agent or routine must decide whether to proceed, ask, or stop. | Fewer interruptions and fewer confirmation turns; reversible decisions do not escalate to the owner. |
| `script-python-condivisi` | Requires searching and reusing CLI scripts before redoing work by hand, and making new scripts generic. | Before repetitive work, or when creating a Python script. | Fewer tokens: deterministic work leaves the prompt and the agent reads a short output. |
| `produzione-brano-ai` | Describes producing an AI track from request to delivery, reusing mastering, transcription and lyric video. | For every new AI song, translation or instrumental, without publishing. | Fewer replans and fewer rewritten scripts; delivery in a single message. |
| `checklist-uscita-distrokid` | Checklist of fields, previously seen errors, and preview before a DistroKid release. | When preparing or submitting a single or album from the browser. | One browser session only and fewer submissions to fix; no unapproved paid extras. |
| `ultra-human-mode` | Rewrites human-facing text removing artificial-writing signals, without changing the facts. | Posts, emails, replies and multilingual drafts that must sound natural. | Higher text quality, without adding invented information. |
| `agent-instructions/coordinatore.md` | Instructions for the agent that routes work and decides on reversible choices in place of the owner. | When configuring the agent that coordinates the others. | One message per delivery and fewer hops between agents. |
| `agent-instructions/agente-specialistico.md` | Instructions for a specialist: scope, script reuse, handoff and approvals. | When configuring an analysis, content, testing or development agent. | Less out-of-scope work and fewer confirmation-only messages. |
| `agent-instructions/routing-modelli-free.md` | Choice order among CLI scripts, free models and cheap fallbacks. | When the agent must choose how to run a task. | Credit savings, with quality control and care for private data. |
| `agent-instructions/soglia-consumo-settimanale.md` | Limits non-blocking work when weekly consumption is high. | Before starting long jobs, or when the weekly limit is near. | Avoids exhausting the quota before the reset. |
| `agent-instructions/handoff-e-anti-sprawl.md` | Long handoffs on files, one owner per phase, zero confirmations between agents. | When several agents pass a piece of work along. | Fewer tokens spent rereading conversations and fewer duplicated agents. |
| `agent-instructions/riuso-script-cli.md` | Short reminder: `--help`, JSON, `--dry-run`, keys only from environment variables. | As a short instruction alongside the repository's scripts. | Shorter output and fewer execution errors. |

## License

These files are part of openbot-scripts and are distributed under the Apache License 2.0. See `LICENSE` and `NOTICE` in the repository root.
