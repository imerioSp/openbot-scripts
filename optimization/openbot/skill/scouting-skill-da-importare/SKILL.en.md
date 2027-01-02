---
name: Scout skill to import
description: Skill to search and evaluate new skills to import into OpenBot agents: repository analysis, license and requirement verification, real-world testing, voting and decision, fork adaptation, registration MCP, agent rules update and final review.
---

## Procedure

1. **Search and analyze**: find new repositories or packages proposed as skills, check their license, structure and documentation.
2. **Requirements verification**: ensure the skill meets OpenBot needs: modularity, clear frontmatter, reusable scripts, i18n support.
3. **Real-world testing**: test the skill in actual agent scenarios, verify it works as expected and doesn't break existing workflows.
4. **Voting and decision**: propose the skill to the coordinator with a score; the coordinator approves or requests changes based on the criteria (zero cost, no deployment without explicit ok, no external contacts).
5. **Fork and adaptation**: if approved, create a fork, adapt the code to OpenBot conventions, update frontmatter and i18n files.
6. **MCP registration**: register the new skill in the MCP system, update agent rules and documentation.
7. **Second review**: run a final review to confirm everything is in order before publishing.