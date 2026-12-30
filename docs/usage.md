# Usage

Once installed, the foundation applies to everything and the skills load when the work calls for them. When you want to be sure, name the skill:

- `sensemaking` when you have notes, logs or opinions and want to know what they really establish.
- `technical-lead` when a choice is hard to undo or people disagree on it.
- `system-integrity` when you review, change or troubleshoot something others rely on.
- `natural-technical-language` when you know what you want to say and need it written for a particular reader.

Natural Technical Language keeps your own voice. The [example profile](../skills/natural-technical-language/references/alex-style.md) shows how to describe a personal style, using a fictional Alex. It's only used when you ask for it. Copy it and make it yours.

## Review and refutation

Ask for `system-integrity-reviewer` when you want an independent look at a change. Give it the target and the requirement, and leave out where you think the problem is.

Ask for `finding-refuter` when you already have findings and want to know which ones hold. Give it each claim, where it is, and what it's supposed to cause.

The reviewer also runs without being asked in two cases:

- after correcting a demonstrated defect that something relies on, as [System Integrity](../skills/system-integrity/SKILL.md) describes;
- once before acceptance, when the Standard approach in the [foundation](../foundation.md) or your project's policy calls for an independent examination.

It doesn't when the work already includes an independent examination of the same state against the same requirement.

## What the reviewers can reach

**Claude Code.** The agents only have `Read`, `Grep` and `Glob`, so they can't write, run commands or go online. They can still read whatever your session can, and in auto mode that includes files outside the project.

To keep the reading inside one directory, start the reviewer as its own session from there:

```sh
claude --agent system-integrity-reviewer --permission-mode dontAsk \
  --append-system-prompt-file <repo>/skills/system-integrity/SKILL.md
```

Both options matter. Without `dontAsk` the session uses your default mode, and without the skill file the reviewer doesn't get its method. In headless tests this denied reads outside the directory. An allow rule in your settings can widen it again, so it's a setting, not a hard boundary.

**Codex.** The roles use the sandbox of the session that starts them. They are told to only read, but nothing enforces it. An `allow` rule in `~/.codex/rules` also runs matching commands outside the sandbox, even with `-s read-only`.

If you need a real boundary, put the process and network isolation outside the AI tool and check it separately. This collection doesn't include that.

## If an agent isn't found

Claude Code looks for agents in `~/.claude/agents` and in the project's `.claude/agents`. An unknown name stops the session, so it won't quietly run without the reviewer's limits. The `claude` command also has to be on your PATH, which isn't always the case when you only use the VS Code extension.
