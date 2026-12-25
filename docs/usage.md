# Usage

Use `sensemaking` to establish what evidence supports, `technical-lead` to frame a consequential choice, `system-integrity` to check fitness for purpose and wider consequences, and `natural-technical-language` to communicate the result. Name the skill explicitly when you need it for a task. The [foundation](../foundation.md) remains the shared working agreement across tasks.

Natural Technical Language preserves the author's voice and writes for the intended audience. The [bundled example profile](../skills/natural-technical-language/references/alex-style.md) applies only when explicitly selected.

## Review and refutation

Ask for `system-integrity-reviewer` to examine a consequential change independently. Give it the target and the requirement. Ask for `finding-refuter` to test specific findings. Give it each claim, its location and its claimed consequence. The reviewer also runs without an explicit request in two cases, unless a qualifying independent examination already covers the same state and requirement: the correction of a demonstrated defect that something relies on, as described in [System Integrity](../skills/system-integrity/SKILL.md), and the one independent examination before acceptance that the Standard approach in the [foundation](../foundation.md) or a project's policy calls for.

- The Codex roles inherit the parent session's sandbox, and that sandbox doesn't make them read-only: an execpolicy `allow` rule in `~/.codex/rules` runs a matching command outside it, even under `-s read-only`. Their read-only behaviour is by instruction only.

The Claude Code agents have only `Read`, `Grep` and `Glob`. That rules out writing, shell, web, MCP and other agents. It doesn't confine reading:

- **As a subagent:** it runs in the parent session's permission mode. Under auto mode it can read whatever the session can.
- **Narrower read scope:** run the reviewer as its own session from the directory under review, with `claude --agent system-integrity-reviewer --permission-mode dontAsk --append-system-prompt-file <repo>/skills/system-integrity/SKILL.md`. Reads outside the directory are then denied by Claude Code's own permission mode. The [G4 headless runs](evaluation/agents/g4.md) observed this on a machine with no allow rules in Claude settings; an allow rule in user or project settings would widen it, as Codex's allow rules did. It is a runtime setting, not an enforced boundary.
- **For an enforced boundary, on either runtime:** use process and network confinement applied outside the runtime and verified with independent probes. This collection doesn't include such confinement; the [historical live runs](evaluation/README.md#historical-live-runs) used a separate harness that isn't distributed.

The agent has to be discoverable:

- Install it at user level, as a symlink in `~/.claude/agents`. That was verified in G7, including the `dontAsk` launch from a directory without its own `.claude` folder. Don't link it into a work repository's `.claude/agents`.
- An unknown agent name stops the session instead of running without the reviewer's tools.
- The `claude` command has to be on the PATH. In a VS Code extension session on 2026-12-09 it wasn't; the extension's bundled binary under `~/.vscode/extensions/anthropic.claude-code-*/resources/native-binary/` works when put on the PATH.

See the [review capability notes](design/review-capability-g4.md) for the historical conditions and limitations.

