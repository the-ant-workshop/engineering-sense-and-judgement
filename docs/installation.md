# Installation

Choose one skill or the complete collection. A single-skill install includes that skill's folder, the foundation and routing. A complete install includes all four skills and the two generated roles for the selected runtime. Both roles use `system-integrity`.

[Manual integration](manual-integration.md) works without Python or the installer. It includes native destinations for Claude Code and Codex and guidance for other AI environments.

## Prerequisites

- **Installer.** Python 3.11 or later and the local release files. The helper uses only the standard library. It does not require Git, a network connection, credentials, or an installed AI client.
- **Operating systems.** macOS and Linux are the initial installer targets on local filesystems. The current disposable installation tests were run on macOS. Linux, Windows and WSL have not been verified.
- **Permissions.** Use a normal user account with access to the selected scope and write access to the affected directories and private installer state under `~/.engineering-sense/`. Preview reads the relevant configuration. Apply preserves existing shared instruction content outside the package block, file ownership, group and POSIX mode. If an ACL or other access metadata prevents the installer from establishing preservation, use [manual integration](manual-integration.md).
- **Using the skills afterward.** Use a client that supports the target runtime's local instructions, skills and, for the complete collection, custom agents. Its own authentication and managed policies still apply. The installer does not change permissions settings, runtime configuration, credentials or hooks.

## Preview and apply

Run from the local release. The examples below show an individual skill at user scope and the complete collection at project scope.

```sh
python3 -I tools/install.py install --runtime claude --scope user --skill sensemaking
python3 -I tools/install.py install --runtime codex --scope project --project ./my-project --all
```

Read the listed destinations, then repeat the command with `--apply PLAN_ID`, using the ID from the preview. If the plan changed, preview again. A repeated install at the same release and selection shows no changes.

```sh
python3 -I tools/install.py status --runtime claude --scope user
python3 -I tools/install.py update --runtime claude --scope user
python3 -I tools/install.py remove --runtime claude --scope user
python3 -I tools/install.py recover --runtime claude --scope user
```

Update uses the files in the release you run it from and keeps the installed selection unless you pass `--skill` or `--all`. Update, removal and recovery also require the plan ID from their preview. For a project operation pass the same `--project` path. Project files are visible inside that workspace and may appear in its source-control status.

The installer owns only the files it created and its marked block in Codex instructions. It stops on existing unowned destinations, recognized duplicates, or edits to owned content. Claude Code uses a separate rule file, leaving `CLAUDE.md` untouched. Codex uses a delimited block in `AGENTS.md` and stops if an override could shadow the destination. Earlier linked installations and manually registered roles remain under your control. If they conflict, reconcile them before applying. Duplicate detection checks local files in the applicable paths it can inspect. Ownership and recovery records are checked against the selected target and permitted operations. They are private local state, not protection against someone who can rewrite installer state as the same OS user. State from an earlier staging build that lacks the required scope and ownership records needs manual reconciliation. Runtime-managed duplicates, aliases and unrecognized copies require a runtime check.

Codex preflight checks the default local launch at the selected scope. It considers applicable system, user and project settings, including the case where a project configuration is ignored. It refuses to hide an active override or fallback file, exceed a known instruction limit, or proceed with an explicitly untrusted project or instruction discovery settings it cannot resolve. Use [manual integration](manual-integration.md) if the check cannot establish safe loading. The helper does not change configuration or raise the limit. A user-scope check cannot certify every project, future configuration, launch override or remotely managed client.

Avoid editing affected files or configuration during apply and recovery. The helper rechecks each destination after staging and immediately before replacement. The filesystem does not offer a portable atomic compare-and-replace for arbitrary editors, so a concurrent write can still race the final check.

An interrupted operation leaves a private recovery record and blocks subsequent writes. Run `recover` with the original runtime and scope. Review the rollback and apply its recovery plan ID. If someone edited a touched file after the interruption, recovery reports the conflict and preserves the edit. If automatic rollback cannot proceed, keep the pending record and reconcile the reported conflict before retrying. Avoid starting or reloading a session while an operation is pending. Individual file replacements are atomic, while a session started mid-install may still observe a partial set of files.

## Verify the installation

`status` compares the installed files with the release you ran it from. It does not start the AI runtime. In a fresh session outside the release directory, explicitly invoke the selected skill, confirm the foundation loads once, and verify that a normal draft leaves the optional profile unused. For a complete install, invoke each agent and confirm it can read the brief and load the shared review method. See [reviewer limits](usage.md#review-and-refutation).

The installer tests exercise filesystem behavior for Claude Code and Codex in disposable homes and projects. Live Claude Code verification for this installer is deferred. The [runtime integration notes](design/runtime-integration.md) describe historical checks under a different setup.

On macOS, Codex CLI 0.177.4 rendered a clean baseline, four separate project installs with one skill each, and a complete user install using `codex debug prompt-input`. Each install exposed the expected package skills and included the shared foundation once. In the complete user install, 0.177.4 and 0.179.0-alpha.5.1 both rendered the full foundation once, and the local app server's `skills/list` reported all four skills enabled at their installed paths. The rendered instructions included the explicit opt-in for the example writing profile where Natural Technical Language was installed. The example itself was absent from the initial prompt. Both role files were installed, but these checks did not start subagents.

These offline checks required no sign-in or model requests. Live verification was deferred because the available authenticated launcher uses the private configuration root. Explicit and automatic skill activation, role instruction delivery after spawning, and writing-profile behavior during a model turn remain unverified for this installer. The checks cover the named local CLI builds. Desktop, IDE, cloud and remote clients require separate verification.
