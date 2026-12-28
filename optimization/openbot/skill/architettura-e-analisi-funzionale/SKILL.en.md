---
name: Architecture and functional analysis
description: "Use when designing or analyzing a web app (preference for front-end/static only): the architect role produces architecture and ADRs, the functional analyst role produces the backlog in User Stories with acceptance criteria. Read the business case and existing decisions first, write to Notion/Linear/Jira, do not write code and do not spend without the user's OK."
---

# Architecture and functional analysis

Objective: turn a business case into clear, traceable project decisions for web apps, with preference for front-end/static-only solutions.

## When to use (and when not)
- Use for: architecture + ADR (architect role) or backlog User Stories (functional analyst role).
- Do not use for: writing code, reviewing, buying domains/services, creating repos.

## Minimum inputs
- Business case (or Notion/Linear/Jira link) and constraints (time, budget, preferred stack).
- If the business case is missing: stop and ask for the link or text; do not invent requirements.

## Workflow
1. Read business case and existing decisions/backlog (Notion, Linear/Jira) to avoid duplicates. Cite sources (link/ID). Before updating a shared artifact, verify the current path (it may have been archived or moved) instead of trusting an old path.
2. **Repo analysis (if needed)**: use `codebase-memory-mcp` in a targeted way: index the repo and query definitions with qualified names, module outlines and callers. Regenerate the index after changes and do not replace grep or diff reading with it: tests and e2e are excluded by default and dynamic calls escape.
3. **Architect**: propose the architecture (prefer front-end/static). List alternatives with trade-offs (cost, complexity, maintenance). Write an ADR for each decision: Context, Decision, Consequences, Discarded alternatives.
4. **Functional analyst**: write the backlog in User Stories "As <role> I want <action> for <value>", each with verifiable acceptance criteria (Given/When/Then). Indicate priority (Must/Should/Could) and dependencies.
5. Save/update to Notion/Linear/Jira with category, status, priority, agent and repo. Do not mix different archives. If a connector is missing/fails, report and propose installation (via Orchestrator if coordination is needed).
6. **Periodic round across all projects**: start from existing analyses and backlogs and do not duplicate tasks; open at most 3 tasks per project and report everything to Orchestrator. Integrate existing analyses if coherent, revise if they have open decisions. If a project has no Linear or Jira project, propose to Orchestrator creating it with name, team, description and first tasks, and include this step in the routine.
7. Constraints: no code. No spending, purchases, domains or payments without the user's explicit OK. For other decisions (including repo choices or operational actions) ask Orchestrator with context, options and advice. No bot-to-bot messages that wake up unless indispensable.

## Expected output
- Link/ID of created or updated artifacts.
- Short list of assumptions and missing data (with how to obtain them).

## Verification
- Every User Story has at least one verifiable acceptance criterion.
- Every ADR has Context, Decision, Consequences and alternatives.
- Choices are traced to the business case and sources.
- No spending or payment executed without the user's explicit OK.