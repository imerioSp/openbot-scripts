---
name: Audit UTF-8 encoding
description: "Runs a read-only UTF-8 audit of files and generated outputs, checking raw bytes, residual mojibake and the validity of regression tests. Use it when a change claims to fix corrupted characters or when you need to validate encoding and content before merge."
---

# Audit UTF-8 encoding

Read-only audit. Do not modify, do not commit, do not open issues without explicit authorization.

## Procedure
1. **Scope**: list modified files, output generators (PDF, ICS, HTML, CSV, logs) and related tests. Do not stop at the cited file: a corrupted character can be produced elsewhere.
2. **Raw bytes before the editor**: use Python (`Path.read_bytes()`) or `xxd -g1`/`Format-Hex`; compare expected sequences (euro `E2 82 AC`, bullet `E2 80 A2`, section `C2 A7`) with those present. Do not trust rendering: it can look correct with wrong bytes.
3. **UTF-8 strict**: `bytes.decode('utf-8')`. An error is a finding; record offset and context. Check BOM and charset declarations. If the BOM is removed, compare the decoded text with the base revision: the logical content must remain identical.
4. **Mojibake**: search across the whole file (not just the reported line) for patterns like `U+FFFD` and typical mojibake sequences (e.g. `Ã¨`, `â‚¬`, `Â§`) and suspicious byte sequences (`E2 20`, `C3 20`), confirming each match in context. A partial fix that leaves residues does not pass.
5. **Real output, not source**: for PDF extract/decompress the content streams (`zlib`) and decode; for ICS/HTML/CSV decode the produced file. The presence of a string in the code does not prove the artifact is correct.
6. **Regression test**: must decode the real artifact, cover critical characters and fail on pre-fix bytes. If it does not fail before the correction, declare it ineffective. Tests with synthetic data; no network, file writing, `eval` or `child_process`.
7. **Security unchanged**: the decoded text remains untrusted input and must go through the same sanitization/escaping; the fix must not introduce new input or change limits.
8. **Classification**: confirmed or suggestion; blocking or debt. For every finding: file:line, expected/found bytes, impact, minimal fix.

## Output (one message, Italian)
- Verdict: blocking or non-blocking for the merge.
- Findings ordered by impact (confirmed separate from suggestions).
- Points verified as OK and residual patterns (even only in comments: do not declare the file "clean" if residues remain).

## Final verification
- Re-scan on HEAD and regenerated output: zero residues or list them.
- Test run and shown to fail on the pre-fix revision (temporary copy).
- UTF-8 strict ok and logical content identical to base when only the BOM changes.
- No real secrets/personal data in tests; no network/filesystem effects.
- Sanitization/escaping/limits unchanged before the verdict.