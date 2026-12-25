# Runtime integration

How the shared foundation, skills and agents reach each runtime, what is documented, what was verified, and what is still open. The repository is the source of truth for the generic capabilities. Each machine wires them into its runtimes separately, and personal or work-specific configuration is not copied between machines.

## Claude Code

Documentation reviewed: code.claude.com docs on memory, sub-agents, skills, permissions, hooks and settings (December 2026). Verified locally on 2.1.308; the `system-integrity` reviewer note records separate checks on 2.1.332.

| Mechanism | Status |
|---|---|
| `@path` imports in CLAUDE.md, including `~` and absolute paths, up to four levels deep; imports from the user-level `~/.claude/CLAUDE.md` load without an approval prompt | Documented. A relative import inside a project was verified on 2.1.308. The user-level import is verified when the foundation is installed. |
| A project-level CLAUDE.md importing a file outside the project | Documented to need a one-time approval. In a headless run the import was not loaded, as expected. |
| Symlinked CLAUDE.md files | Not documented for normal sessions. Use an import instead. |
| Custom subagents load the CLAUDE.md hierarchy, including the user-level file | Documented, and verified on 2.1.308. The built-in Explore, Plan and web-fetch agents and agents with `omitClaudeMd: true` do not. |
| Auto memory in subagents | Documented as not loaded. Rules that agents need must live in skills or the foundation, not in memory. |
| `skills:` in agent frontmatter preloads the full skill content | Documented, and verified on 2.1.308 and 2.1.332. |
| `tools:` allowlist in agent frontmatter | Documented, and verified: with `Read, Grep, Glob` there is no write, shell, web, agent or MCP tool. MCP server instructions still appear in the agent's context. |
| Read scope of a read-only subagent | Not bounded by the allowlist, and there's no documented per-agent path restriction. Reads outside the working directory follow the parent session's permission mode. Verified on 2.1.308 with a canary file outside the working directory: in a headless default-mode run, Read, Glob and Grep were denied; in auto mode, all three succeeded without a prompt. |
| `permissionMode: plan` in a subagent | Documented as ignored when the parent runs in acceptEdits, auto or bypass mode. Not relied on. |
| Symlinked skill folders | Documented: they load once even when several locations point at the same target. Verified. |
| Symlinked agent definition files | Not documented. Project-level `.claude/agents/*.md` symlinks load and run on 2.1.308 (verified in G4). User-level `~/.claude/agents` symlinks load and run too (verified in G7). |
| Agent run as the main session (`--agent`) | Verified on 2.1.308: the `tools:` allowlist applies, `skills:` preloading does not (use `--append-system-prompt-file`), and frontmatter `permissionMode` is ignored; the CLI flag or the default mode decides. In `dontAsk` mode, Read, Glob and Grep outside the working directory, including through symlinks and `../`, were denied without a prompt. |
| Subagent context | Documented: a fresh context without the parent conversation; the brief the parent writes is its only task input. Under auto mode the subagent runs in the parent's mode, and frontmatter `permissionMode` is ignored. |
| Hook failure behaviour | Documented: a `PreToolUse` hook fails open on errors and timeouts unless it sets `"onFailure": "block"` (2.1.295 and later). Frontmatter hooks in project agents don't run in untrusted or `-p` sessions. Not used in this repository. |
| Preventing delegation to one agent | Documented: an `Agent(<name>)` deny rule in settings. There's no frontmatter switch. |
| Skill `allowed-tools` | Grants those tools without prompting for the turn. Not used in this repository. |
| claude.ai-synced skills | They load next to local skills under the `anthropic-skills:` prefix. A bare `/name` runs the local skill. They can be turned off per skill with a `Skill(anthropic-skills:<name>)` deny rule, or all at once with `syncClaudeAiSkills: false`. |
| Description-based skill activation | Unreliable: in the `system-integrity` v1 evaluation the skill was never loaded automatically. Always-on behaviour belongs in the foundation. Explicit invocation (`/name`, or naming the skill) is reliable. |
| Routing in the user-level CLAUDE.md | Works when it names concrete situations. `technical-lead` loaded in its consequential cases (G5, G7). `system-integrity` loaded in none of the G7 review, refutation and troubleshooting runs while its routing said "work that touches something others rely on", and in 6 of 6 on 2.1.322 after the routing and description named reviewing, diagnosing and changing shared things, with no load outside those scenarios (`docs/evaluation/workflows/activation.md`). |

### Suggested user-level CLAUDE.md

Machine-specific, so not installed from this repository. Each machine keeps its own file.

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

The foundation, skills and roles can be used without Codex or the external fixture harness. For current setup and verification, see [installation](../installation.md) or [manual integration](../manual-integration.md). The read-only `tools/runtime_sync.py check-install claude` checks the historical linked layout.

## Codex

Historical setup (verified 2026-12-07, 2026-12-09 and 2026-12-12): `~/.codex/skills` symlinked the four skills, `~/.codex/AGENTS.md` held a copy of `foundation.md` followed by a Codex routing section, and `config.toml` declared the reviewer and, from 2026-12-12, the refuter role. The read-only legacy check detected drift in a stale copy of the foundation. The Codex desktop app was outside those checks.

Documented (learn.chatgpt.com Codex docs, December 2026):

- **Execpolicy rules bypass the sandbox (established 2026-12-12, 0.177.1).** `~/.codex/rules/*.rules` accumulate from interactive "always allow" approvals. A command fully matched by an `allow` rule runs outside Codex's sandbox (source: `core/src/exec_policy.rs`, `core/src/tools/sandboxing.rs` at a September 2026 revision; historical verification used 0.177.1). `-s read-only` doesn't prevent it, and `--ignore-user-config` doesn't disable the rules (it skips only `config.toml`); `codex exec --ignore-rules` does. `codex execpolicy check --rules <file> -- <command>` shows the decision without running anything. A read-only sandbox also allows reading the whole filesystem.
- Codex's seatbelt can't run inside another seatbelt (`sandbox_apply: Operation not permitted`), so under an outer confinement Codex runs with its own sandbox off.
- Global instructions come from `~/.codex/AGENTS.md`, or `AGENTS.override.md` when present, combined with project AGENTS.md files from the git root down and capped at 32 KiB. There is no import mechanism, so the foundation has to be the file's content or the file itself.
- User skills live in `~/.agents/skills`, and symlinked skill folders are documented as supported. The `system-integrity` note found `~/.codex/skills` symlinks working on CLI 0.171.0-alpha.13.2.
- Custom agent roles are TOML files in `~/.codex/agents/`. They inherit the parent session's sandbox and approvals, so a role cannot be made read-only on its own. Symlinked role files are not followed on the tested build; declare roles in `config.toml` instead.

Open questions:

1. Does the desktop app read `~/.codex/AGENTS.md`, and does it follow a symlink there (for example to `foundation.md`)?
2. Does the app scan `~/.agents/skills`, `~/.codex/skills`, or both, and does it follow symlinked skill folders?
3. Do Codex subagents receive the AGENTS.md chain?
4. How do the app's approval presets map to `sandbox_mode`, `approval_policy` and `default_permissions`?

For current installs, follow the [installation guide](../installation.md#preview-and-apply). Use the installer's `status` and `update` commands for installer-managed files, or follow [manual integration](../manual-integration.md#load-the-foundation) to maintain the foundation in your active instructions. When installer records are present for the user, the legacy checker exits without assessing either layout, even if a legacy setup also exists.

## Reading the installation evidence

A working-tree link or import follows the current checkout. A copied instruction file can drift and needs its own consistency check. User-level agent discovery and the read boundary were exercised in headless sessions under the specific conditions above. Interactive sessions and trusted project allow rules remain separate cases. See the [five-principle evaluation](../evaluation/five-principles-evaluation.md#installation-evidence) for the Claude-only installation findings and regression evidence.
