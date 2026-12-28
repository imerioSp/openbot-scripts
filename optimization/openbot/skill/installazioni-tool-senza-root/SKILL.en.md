---
name: Installing tools without root
description: Install tools and packages on a server without root using micromamba
  in user space and wrappers in a directory already in the PATH. Use it when sudo is
  missing or unavailable and you need tools like poppler, qpdf, ghostscript, zip,
  Java or epubcheck.
---

## Procedure

1. **Check privileges.** Run `id -u` and `command -v sudo`. If you are not root and `sudo` is missing or does not work, proceed only in user space. Rule: do not suggest or attempt `sudo apt install` when sudo does not exist, because it fails and wastes time.

2. **Choose the destination directories.** Keep environments under a dedicated directory (e.g. `/data/tools`) and expose the binaries in a directory already in the `PATH` (e.g. `/data/.local/bin`). Check with `echo "$PATH"` and create missing directories with `mkdir -p`. Rule: do not use `export PATH=...` in one session, because it does not survive the next session.

3. **Install or reuse micromamba.** If it is missing, download the static binary (`curl -Ls https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xvj bin/micromamba`) and put it in `/data/.local/bin`, so it is reachable without activation. Rule: micromamba does not require root, unlike apt.

4. **Create an environment per tool family.** Example: `micromamba create -p /data/tools/pdfenv -c conda-forge poppler qpdf ghostscript zip openjdk -y`. Rule: do not install into the base, because a broken package compromises all the others.

5. **Expose the commands.** For each binary you need, create a wrapper or a symlink in `/data/.local/bin` pointing to the environment's executable (e.g. via `micromamba run -p /data/tools/pdfenv <cmd>` or an absolute path). Rule: in the wrappers set the required variables (e.g. `JAVA_HOME`) because standalone tools often cannot find the interpreter.

6. **Handle standalone tools.** For programs distributed as an archive (e.g. epubcheck): unpack them under `/data/tools/<name>` and create a wrapper in `/data/.local/bin` that invokes the script or the jar with the environment's interpreter. Rule: do not copy only the jar, because it loses the supporting libraries that sit next to it.

7. **Verify every tool before declaring the installation.** Run each one's own version option (`--version`, `-v`, `-version`). Rule: capture stderr as well and check the exit code, because many tools print the version on stderr or exit with a non-zero code.

8. **Run a minimal functional test.** E.g. `pdfinfo` on a PDF, `qpdf --check`, `gs -v`, `zip -v`, `epubcheck` on a valid EPUB. Rule: the mere presence of the binary does not prove that shared libraries are resolved.

9. **Document.** Note in `AGENTS.md` or in a README the environment paths, the wrappers created and the verification command, so later sessions do not repeat the discovery.

## Result format

- Reply in Italian, concise.
- Before each change, explain in one line what you will do.
- List the installed tools with path and verified version.
- Report what is missing or that still requires a system action, without requesting system installations.
- Do not show keys, tokens or secrets.

## Final verification

- `command -v <tool>` resolves in `/data/.local/bin`.
- `<tool> --version` (or the equivalent option) returns the expected version.
- A real representative command works (e.g. generating or validating a file).
- Repeating the commands in a new shell leaves the tool reachable, a sign that the persistent PATH and the wrappers are correct.
