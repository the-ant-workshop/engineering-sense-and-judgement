# Manual integration

You don't need Python or the installer for this, only a file manager and a text editor. Copy the files, put them where your AI tool reads its instructions, and check that they loaded. For Claude Code and Codex, the folders are [listed below](#native-folders-for-claude-code-and-codex).

## Load the foundation

1. Add [foundation.md](../foundation.md) to the instructions your tool loads in every session. If it has no place for that, give it the file at the start of each session that needs it.
2. Leave the instructions you already have in place, and don't change which ones take precedence.
3. Check in a session that the whole foundation is there, and only once.

## Add a skill

1. Copy the whole [skill folder](../skills/), including `SKILL.md` and `references/` if there is one.
2. If your tool finds Agent Skills folders by itself, put the copy where it looks for them, and call the skill by name the first time.
3. If it doesn't, give it the `SKILL.md` together with the task, and make the files it refers to available. If the tool can't follow the relative paths, attach the reference the skill asks for.

Only add the skills you want to use, and the routing for those. The [example writing profile](../skills/natural-technical-language/references/alex-style.md) is optional and only applies when you ask for it.

## Adapt the review roles

For Claude Code and Codex you can copy the ready-made versions from the table below. For another tool, start from the [role definitions](../roles/). Both roles use `system-integrity`.

1. Replace `{{skills}}` with how the reviewer gets that skill.
2. Replace `{{capabilities}}` with what your tool really allows the reviewer to do.
3. Keep what the role says about its input, evidence and output.
4. Start the reviewer in a fresh context. Give it the target, and the requirement or the findings it should check.

The reviewer's verdict isn't an approval. That stays with whoever owns the decision.

Telling a role to only read doesn't enforce it. For that you need actual tool and permission controls. If the reviewer can't get a separate context, the evidence it needs or those controls, say what it couldn't establish. If your tool can't give you an independent reviewer, a person can do the review instead.

## Native folders for Claude Code and Codex

| Component | Claude Code | Codex |
|---|---|---|
| User skill folders | `~/.claude/skills/` | `~/.agents/skills/` |
| Project skill folders | `.claude/skills/` | `.agents/skills/` |
| User foundation | An unscoped rule in `~/.claude/rules/` or an import from `~/.claude/CLAUDE.md` | Merge into the active global `AGENTS.md` instructions |
| Project foundation | An unscoped rule in `.claude/rules/` or an import from the project's `CLAUDE.md` | Merge into the project's active `AGENTS.md` instructions |
| User roles | Copy [generated Claude definitions](../agents/claude/) to `~/.claude/agents/` | Copy [generated Codex definitions](../agents/codex/) to `~/.codex/agents/` |
| Project roles | Copy to `.claude/agents/` | Copy to `.codex/agents/` |

If you changed the Claude or Codex configuration folder, use yours instead of the defaults. Codex may load `AGENTS.override.md` ahead of `AGENTS.md`, so check which instructions are active before you merge anything.

Then add the [routing](#example-routing) for what you installed. Don't use the same skill or agent name in both your user and project folders. To remove everything later, delete the copies and the text you added.

These folders are for local use. Start a fresh session and check that the foundation, the skill references and the reviewer instructions all reach it before you rely on them. The same steps should also fit another AI tool, but don't take that as tested.

## Example routing

Skill descriptions alone don't load skills reliably, so name the situations in your own instructions. This is an example for a user-level `CLAUDE.md`. Keep the parts for what you installed. Codex has no imports, so there the text of `foundation.md` goes into `AGENTS.md` instead of the first line.

```markdown
@<path-to-repo>/foundation.md

# Claude Code on this machine

## System integrity

Load the `system-integrity` skill when the work is one of these, whether it is being discussed,
planned, done or reviewed:

- reviewing a change, pull request, design, configuration, plan or set of findings before someone
  relies on it;
- diagnosing a failure, an incident or behaviour nobody expected;
- changing something other people, systems or environments use: an interface, schema or data
  format, stored data, configuration, permissions or access, a deployment or pipeline, or a
  documented process;
- deciding whether such a change or release is safe to go ahead.

The skill is the authoritative description of the method; load it when such work starts rather
than working from this summary, and always when the user asks for it.

- Scale depth to the actual risk and complexity. Trivial, isolated tasks (a local script, a typo,
  a question about how something works) stay simple and need no skill load. Isolation decides
  that, not the size of the diff.
- Your own implementation counts as changing, and verifying or choosing between proposed fixes
  counts as reviewing. When the work moves from discussing into either, check again.
- It grants no authority to act; project instructions, guardrails and permissions take precedence.

## Technical Lead

Apply the `technical-lead` skill to meaningful technical decisions: architecture and technology
choices, consequential trade-offs, whether to start, continue, change or stop a direction, technical
disagreements, and work where a direction is being chosen implicitly. Load it rather than working
from this summary, and always when the user asks for it.

- Involve it more as consequences grow and reversibility shrinks. Routine, easily reversible
  choices get a pick and a reason without loading it.
- When a direction is being chosen inside other work, name it and its one-way part briefly and
  carry on with the work.
- In brainstorming or exploring, it only sharpens options and the questions that decide between
  them; it doesn't force a recommendation.

## Agents

Don't spawn `system-integrity-reviewer` or `finding-refuter` automatically; use them only when
the user asks for them by name. Two exceptions, both for `system-integrity-reviewer`, and only when no qualifying
independent examination of the same state against the same requirement is already part of the work:

- the correction of a demonstrated defect that something relies on, as `system-integrity` describes;
- the one independent examination before acceptance that the chosen execution approach (Standard, or a project's
  policy) calls for.
```
