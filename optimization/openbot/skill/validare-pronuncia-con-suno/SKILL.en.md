---
name: Validate pronunciation with Suno
description: Runs a real A/B on Suno to understand whether a guided spelling actually changes the sung pronunciation, then updates the contents distinguishing what is tested from what remains a hypothesis. Use it when you need to validate accents, doubled letters, hiatus, or other phonetic corrections before publishing them, or when new test outcomes arrive.
---

# Validate pronunciation with Suno

## Procedure

1. **Ask ok for credits and account.** Use the Suno account and credits only with explicit authorization. Don't publish and don't spend anything else without ok.
2. **Choose a single test verse**, identical for A and B, containing the target words. Change only one variable at a time, otherwise the difference isn't attributable.
3. **Define A and B:** A is the normal spelling, B the guided spelling to verify (accent, hyphen, syllable division). Note the variants exactly.
4. **Count the credits before generating.** A generation costs N credits and every take adds up: calculate how many A/B pairs you can really do. With few credits the test remains an indication, not proof.
5. **Generate with the Suno MCP connector** (audio creation, waiting, analysis, voices). Keep style, voice, and parameters identical for A and B.
6. **Compare within the same track, with 2 takes per variant.** Don't compare different tracks. Ask yourself only: did the target word change? If yes, the case is tested with an outcome; if no, the correction must be downgraded.
7. **Record the state of each case:** tested-confirmed, `[testato: nessun effetto]`, incomplete, untested. Don't count among the active corrections a case refuted or lacking an A/B outcome. A copyright filter or an error is not an outcome: it's an incomplete test.
8. **Update the indicated files** (client IT and EN versions, or only the requested ones): remove refuted corrections, mark `[ipotesi]` and `[non testato]`, update the count, results section, checklist, and remaining credits.
9. **Don't touch the internal master** if the request concerns only the client versions, and **don't publish** without ok.
10. **Reply with what you changed** and the new count of active corrections.

### Rules to avoid the typical errors

- Accent (e.g. a paroxytone or oxytone word): it may not change the output, because the model often ignores the graphic mark. Don't present it as a solution without an A/B comparison.
- Hyphen: it doesn't create a pause in doubled letters or in the hiatus. Don't propose it as an automatic fix.
- Doubled letters: they often come out geminated already with the normal spelling. Verify the base case before inventing a guided spelling.
- Hiatus: two adjacent vowels may already be separated. Test a generation with multiple takes, not a single listen.
- GL, GN, SC, and emphasis: in the extended test the guided spelling (fami-lia, fami-lya, si-nyo-ra, shenza, amooore) did not change the pronunciation reliably. Don't add them to the active corrections without a new A/B.
- Copyright filter: it may block a variant. Report the case as incomplete and deduce nothing from it about pronunciation.

## How the user wants the result

- Clear Italian, direct tone with "you"; in client versions no internal names, accounts, or production sections.
- Every correction has an explicit state: tested (with outcome), hypothesis, or untested/incomplete.
- No invented numbers: always declare the remaining credits and what is missing.
- Counts consistent across title, subtitle, results section, and checklist (total cases distinct from active corrections).
- If you update Italian and English, keep them aligned and with the correct language marker.
- With few credits write clearly "indicazione, non prova".

## How to verify

- Every A/B case reports: variant A, variant B, number of takes, outcome.
- Refuted cases are marked `[testato: nessun effetto]` and no refuted correction is still listed as active.
- Active corrections = total cases − refuted cases − untested or incomplete cases.
- Remaining credits are noted and consistent with whether more tests are possible.
- Client versions contain no internal names; passages in another language have the correct `lang` marker.
- The internal master is unchanged unless requested and nothing was published without ok.