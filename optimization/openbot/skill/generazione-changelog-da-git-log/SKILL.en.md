---
name: Changelog generation from git log
description: "Generate a changelog draft by reading git history (git log) between two refs (tags, commits, or a range): group commits by type, flag breaking changes, and produce release notes in Markdown ready for review. Use when a changelog or release notes need to be prepared."
---

# Changelog generation from git log

Use this skill when you need to prepare a changelog or release notes from git commits, without inventing changes that are not in the log.

## Basic rules
- Read-only on the repository: do not commit, tag, push, or publish a release.
- Do not invent entries: every changelog item must map to a real commit (include the short hash or ref).
- No secrets in content: if a commit message contains a secret, redact it and report the issue.
- No spending and no publishing without explicit OK.

## Procedure

1. **Define the range.** Ask for or derive the two refs: start and end tag/commit (e.g. `v1.2.0..HEAD`, latest tag..HEAD). Confirm the current branch (`git status --short`, `git log --oneline -5`).
2. **Collect commits.** Use `git log --no-merges --pretty=format:'%h%x09%s%x09%an%x09%ad' --date=short <from>..<to>`. For bodies/details: `git show --name-only <hash>`. For tag-to-tag: `git log --oneline <tag1>..<tag2>`.
3. **Group changes.** Classify by type (feat, fix, docs, refactor, test, chore, perf, security). If messages follow Conventional Commits, use the prefix; otherwise infer from the message and touched files, and mark uncertainty.
4. **Highlight key items.** Separate breaking changes (`!` or `BREAKING CHANGE`), security fixes, and migrations/user actions required.
5. **Write the Markdown draft.** Suggested structure: `## [version] - YYYY-MM-DD`, then sections `### Added`, `### Fixed`, `### Security`, `### Action required` (only those present). One clear line per item, no needless jargon.
6. **Verify.** Check that item count matches relevant commits, there are no duplicates, and date/version are correct. List ambiguous commits to clarify.

## Expected result
- A Markdown changelog draft (file or message) with the range used, sections by type, and commit references.
- A list of ambiguous or excluded commits (merges, empty commits) with a reason.

## Verification
- Every item points to a real commit in the range.
- No invented changes; uncertain items are marked "to confirm".
- No commit/tag/push performed.
