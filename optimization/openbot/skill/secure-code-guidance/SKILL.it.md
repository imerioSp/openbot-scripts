---
name: secure-code-guidance
description: Review or write Python, JavaScript, TypeScript, or Go code using
  secure defaults, and review pull requests from their current HEAD before
  judging a diff. Use only for explicit security guidance, security reviews, or
  secure implementation requests, not ordinary code review.
---

<!-- Modified by OpenBot from OpenAI's security-best-practices skill. See NOTICE.txt. -->

# Secure Code Guidance

Ground the work in the repository before giving security advice. Identify the languages, frameworks, exposed entry points, trust boundaries, and existing project rules that apply.

## Pull request security review

When the task is a PR review, follow these steps in order:

1. **Start from the PR's current HEAD, not the SHA named in the request**: the branch may have new commits that resolve conflicts or change the diff. Use `gh pr checkout <N>`, or `git fetch origin pull/<N>/head` and check out that commit, then record `git rev-parse HEAD`.
2. **Read the PR context before the diff**: `gh pr view <N> --json title,body,baseRefName,headRefOid,mergeable,mergeableState,statusCheckRollup`. Check existing reviews and comments (`gh pr view <N> --comments`, `gh api repos/<owner>/<repo>/pulls/<N>/reviews`) before opening any issue, so you do not duplicate a finding already reported.
3. **Compare against the base**: `git diff origin/<base>...HEAD` (three dots) and review the changed paths together with their callers and tests.
4. **Verify locally on that HEAD** with the project's own lint, test, and build commands. Do not rely on the local result declared by another agent.
5. **Interpret CI state before blaming the code**: `mergeable_state` `blocked` means required checks are red, `dirty` means merge conflicts. For a red required check, read the failing run's annotations or logs (`gh run view <run-id> --log-failed`, or the checks API) and distinguish an infrastructure failure such as GitHub Actions billing from a code error.
6. **Report and gate**: give each finding a severity, file and line, impact or abuse path, and the smallest practical remediation; separate confirmed vulnerabilities from defense-in-depth suggestions. Open an issue only for a real, non-duplicated finding, and do not modify, commit, merge, or deploy without explicit approval.

Never print a secret found in the diff or logs: reference the file and line only.

## Automated pass first (tools on this server)

When the code is on disk, run the scanners before the manual review:

- **Semgrep** (all supported languages): `semgrep --config auto --error <path>`, or the project's own config when it has one (`.semgrep.yml`).
- **Bandit** (Python): `bandit -r <path> -f txt -x .venv,node_modules,tests` (adjust the exclusions to the project).

Treat scanner output as leads, not verdicts: open each hit, check whether it is on a reachable path, and keep only findings you can explain with code. Never auto-fix, never paste raw scanner noise into the report, and do not install extra rules or packages: ask Configuratore instead.

For a review, report only concrete issues supported by code evidence. Give each finding a severity, impact, location, and smallest practical remediation. Distinguish confirmed vulnerabilities from defense-in-depth suggestions, and do not inflate local-development choices into production findings.

For implementation, prefer secure defaults that preserve intended behavior. Pay particular attention to authorization at resource boundaries, validation of untrusted input, injection risks, secret handling, unsafe deserialization, path traversal, outbound request controls, and sensitive data exposure.

Before proposing a change, inspect callers and tests for compatibility constraints. Verify fixes with the narrowest relevant checks. If the requested stack falls outside Python, JavaScript, TypeScript, or Go, state that this skill has no stack-specific guidance and limit the response to well-established general principles.
