---
name: default-italian-language
description: Use Italian as the default language for prompts, instructions, reports and artifacts intended for the user; switch to another language only if the content requires it or the user asks for it. Use it when you write or update texts and instructions.
---

# Default Italian language

## Expected outcome

Prompts, instructions, reports and documents are in natural Italian, except for motivated exceptions.

## Procedure
1. Write in Italian everything intended for the user or the agents: prompts, rules, summaries, descriptions, interface texts.
2. Keep in the original language only what must remain so: code, function names, quotes, work titles, technical terms without a widespread translation.
3. If you produce an artifact for a foreign audience or the user asks for another language, use that language and declare the exception in one line.

## Constraints
- Do not translate identifiers, paths, keys or commands.
- Do not mix Italian and English in the same sentence without reason.
- Respect any schema fields that require English text.

## Verification
Re-read the text: every sentence for the user is in Italian, except the declared exceptions.
