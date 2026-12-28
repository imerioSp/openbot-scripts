---
name: npm installs on Windows
description: "Installs npm packages on Windows bypassing the PowerShell execution
  policy block using npm.cmd, updating package.json and package-lock.json."
---

# npm installs on Windows

## When to use
When you need to install or update npm dependencies on Windows and the `npm` command fails due to the PowerShell execution policy, even with administrator rights.

## Procedure
1. Go to the project folder (target repo).
2. Always use `npm.cmd` instead of `npm`:
   - normal dependency: `npm.cmd install <package>`
   - devDependency: `npm.cmd install <package> --save-dev`
   - specific version: `npm.cmd install <package>@<version>`
3. Wait for completion and verify that `package.json` and `package-lock.json` are updated.
4. Check the install with `npm.cmd ls <package>` or by inspecting `node_modules`.

## Rules
- Do not use the standard `npm` command when the PowerShell policy blocks it; use `npm.cmd` directly.
- Do not modify credentials or accounts; limit yourself to installing and updating manifests.
- Pre-existing vulnerabilities are not to be touched unless explicitly requested.

## Result verification
- The package appears in `package.json` (and `devDependencies` if requested).
- `package-lock.json` is updated.
- `npm.cmd ls <package>` confirms the installed version.