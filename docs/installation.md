# Installation

Install one skill or everything. One skill comes with the foundation and the routing it needs. The complete install has all four skills, the foundation and both review agents.

If you'd rather copy the files yourself, or use another AI tool, see [manual integration](manual-integration.md).

## What you need

- Python 3.11 or later and a local copy of this repository. Nothing else to install, and no network needed.
- macOS or Linux, on a local filesystem. I tested it on macOS only. Windows and WSL haven't been tried.
- A normal user account that can write to your Claude Code or Codex folders. The installer keeps its own records in `~/.engineering-sense/`.

It doesn't touch your permission settings, credentials, hooks or runtime configuration.

## Preview and apply

Run it from the repository. One skill for your user, or everything for one project:

```sh
python3 -I tools/install.py install --runtime claude --scope user --skill sensemaking
python3 -I tools/install.py install --runtime codex --scope project --project ./my-project --all
```

This only shows what would change. If it looks right, run the same command again with `--apply PLAN_ID`, using the ID from the preview. If something changed in between, preview again.

The other commands work the same way:

```sh
python3 -I tools/install.py status --runtime claude --scope user
python3 -I tools/install.py update --runtime claude --scope user
python3 -I tools/install.py remove --runtime claude --scope user
python3 -I tools/install.py recover --runtime claude --scope user
```

`update`, `remove` and `recover` also need the plan ID from their preview. `update` uses the release you run it from and keeps your selection unless you pass `--skill` or `--all`. For a project, pass the same `--project` path. Project files can show up in that project's git status.

## Where it goes

- **Claude Code:** a separate rule file. Your `CLAUDE.md` stays as it is.
- **Codex:** a marked block in `AGENTS.md`. The rest of the file stays as it is.

The installer only changes what it created. It stops if it finds:

- a file it doesn't own where it wants to write, or a copy of the same skill or agent;
- edits in the files or the block it installed;
- a Codex override or fallback file that would hide the instructions, instructions that would go over a known size limit, an untrusted project, or discovery settings it can't work out;
- file permissions, such as an ACL, that it can't be sure to preserve.

Sort out what it reports and try again, or use [manual integration](manual-integration.md). An older setup with links or roles you registered yourself stays yours to clean up, and so do installer records from an early build that lacks ownership details.

It can only see local files. It can't rule out duplicates the tool manages itself, or settings that change later, come from a launch option or are managed remotely.

## If it gets interrupted

Run `recover` with the same runtime and scope, check the rollback, then apply it with its plan ID. Until then nothing else can be installed. If you edited one of the files in the meantime, it keeps your edit and tells you about the conflict. If the rollback can't go through, keep the record, resolve the conflict and run it again.

Don't edit the affected files or start a session while an install or recovery is running. The installer checks each file again right before replacing it, but another program can still write at the same moment, and a session started halfway can see only some of the files.

The records in `~/.engineering-sense/` are there for recovery, not for security. Anything running as your user can change them.

## Verify the installation

`status` compares the installed files with the release you run it from. It doesn't start the AI tool, so check that part yourself in a fresh session outside this repository:

1. Call the skill by name and see that it loads.
2. Check that the foundation is there, and only once.
3. With Natural Technical Language, ask for a normal draft and check that it doesn't use the example profile.
4. With the complete install, call each agent and check that it can read your brief and knows the review method.

[Usage](usage.md#what-the-reviewers-can-reach) says what the agents can and can't reach.

## What was checked

The installer's tests run on temporary folders for both Claude Code and Codex, and cover the files only.

For Codex I also checked, on macOS and without calling a model, that the CLI finds the skills and loads the foundation once: 0.177.4 for single skills in a project, and 0.177.4 and 0.179.0-alpha.5.1 for the complete user install. That didn't start the agents.

Still open with this installer: skills and agents in a live session on either tool, and the desktop, IDE and cloud versions.
