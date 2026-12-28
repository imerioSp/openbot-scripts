---
name: Paper decoder
description: Extracts from a dense scientific paper the question, the method, the key results, and the limitations, in a form readable in a few minutes. Use it when you need to understand a technical or scientific article without reading it all.
---

# Paper decoder

## Goal
Make a paper understandable in 5-10 minutes, without losing the essentials.

## Procedure
1. **Question**: what the paper is trying to answer (one sentence).
2. **Context**: why the question matters and what was known before.
3. **Method**: how they sought the answer (data, sample, technique), in 3-5 lines.
4. **Key results**: 3-5 bullets with numbers and direction of the effect.
5. **Limitations**: what the paper does not prove, bias, generalizability.
6. **Takeaway**: one sentence on what changes in practice.

## Rules
- Do not invent numbers or results: if not present, write "not reported".
- Distinguish correlation from causation.
- Flag if the paper is a preprint, retracted, or not peer-reviewed.

## Verification
Output: question, context, method, results, limitations, takeaway — all in less than one page.