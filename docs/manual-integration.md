# Manual integration

Use the collection's Markdown instructions and the integration points your environment provides. You can do this with a file manager and text editor. No Python or installer is needed.

## Load the foundation

Load [foundation.md](../foundation.md) once through the environment's persistent instructions, or supply it explicitly for the current session. Preserve the environment's existing instructions and their authority. Check that the full foundation reaches the session and that a second copy has not also been loaded. In an environment without a persistent instruction mechanism, repeat this step for each session that needs it.

## Add a skill

Copy the whole [skill folder](../skills/), including `SKILL.md` and any `references/`. If your environment discovers Agent Skills folders, use its discovery location and invoke the selected skill explicitly the first time. Otherwise supply the relevant `SKILL.md` with the task and make the referenced files available. If relative paths cannot resolve, attach the reference the skill calls for. Install only the routing and capabilities you intend to use. The [example writing profile](../skills/natural-technical-language/references/alex-style.md) is optional and applies only when explicitly selected.

## Adapt the review roles

Use the [canonical role definitions](../roles/) as the source for an adapter. Both roles use `system-integrity`. Fill the skill slot with how the reviewer receives that skill, and the capability slot with what the environment actually permits. Keep the role's input, evidence and output requirements. Give the reviewer a fresh context and a brief with the target and the applicable requirement or findings. Keep the reviewer verdict distinct from the decision owner's approval.

A role instruction can require read-only conduct. An enforced boundary requires actual tool and permission controls. If isolated context, relevant evidence or the necessary controls are unavailable, say what the reviewer could not establish. You can use a separate human examiner when the environment cannot provide an independent reviewer.

## Native folders for Claude Code and Codex

| Component | Claude Code | Codex |
|---|---|---|
| User skill folders | `~/.claude/skills/` | `~/.agents/skills/` |
| Project skill folders | `.claude/skills/` | `.agents/skills/` |
| User foundation | An unscoped rule in `~/.claude/rules/` or an import from `~/.claude/CLAUDE.md` | Merge into the active global `AGENTS.md` instructions |
| Project foundation | An unscoped rule in `.claude/rules/` or an import from the project's `CLAUDE.md` | Merge into the project's active `AGENTS.md` instructions |
| User roles | Copy [generated Claude definitions](../agents/claude/) to `~/.claude/agents/` | Copy [generated Codex definitions](../agents/codex/) to `~/.codex/agents/` |
| Project roles | Copy to `.claude/agents/` | Copy to `.codex/agents/` |

Use your configured Claude or Codex configuration root where it differs from the defaults. Codex may load `AGENTS.override.md` ahead of `AGENTS.md`. Review the active instructions before merging. See the [example routing](#example-routing) below and include only the entries matching the installed components. Avoid duplicate names across scopes. To remove a manual install, remove the copies and instruction text you added.

These destinations describe local integrations. Start a fresh session and check delivery of the foundation, skill references and reviewer instructions before relying on them. This procedure can be applied to another AI environment without asserting that the environment has been tested.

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
