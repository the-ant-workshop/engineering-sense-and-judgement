# `system-integrity` v1 implementation note

## Files

- `skills/system-integrity/SKILL.md` — the single behavioural source.
- `agents/claude/system-integrity-reviewer.md` — Claude Code subagent (thin; preloads the skill).
- `agents/codex/system-integrity-reviewer.toml` — Codex custom agent role (thin; points to the skill).
- `tests/system-integrity/fixtures.md`, `tests/system-integrity/evaluation.md`.
- Symlinks: `~/.claude/skills/system-integrity`, `~/.claude/agents/system-integrity-reviewer.md`, `~/.codex/skills/system-integrity`.
- Codex role declared in `~/.codex/config.toml` as `[agents.system-integrity-reviewer] config_file = <this repo>/agents/codex/system-integrity-reviewer.toml`. A symlink in `~/.codex/agents/` is discovered but cannot be applied: Codex reads role files without following symlinks (verified: "Too many levels of symbolic links", role reported as "agent type is currently not available").

No reviewer skill was created: both tools support real agent definitions that reuse the shared skill.

## Design choices

- One skill owns purpose, correctness, materiality, proportion and review discipline; `sensemaking` keeps evidence status and `natural-technical-language` keeps wording. The skill names them rather than restating their rules.
- "Adversarial" applies to claims and guarantees, never to people; "no material findings" is a valid result. Findings are ordered by consequence and marked material or optional; no scores or P-levels.
- Agent definitions carry only constraints and the output order; all behaviour lives in the skill.

## Permission guarantees (verified, not assumed)

### Claude Code 2.1.332

- `tools: Read, Grep, Glob` is an allowlist: the subagent has no Write, Edit, Bash, Agent, web or MCP tools. Verified in a disposable git repository: the subagent reported only these three tools, quoted the preloaded skill's first heading, and could not create a file or run a shell command because no such tool existed. The tool-call trace shows only `Glob`; the filesystem showed no new file.
- No `permissionMode` is set: the guarantee comes from tool absence, which no parent permission mode can add back. Not reproduced under a `bypassPermissions` parent (that nested run was refused by this session's safety classifier); tool absence makes the parent mode irrelevant, but the user can run that check directly.
- No `Agent` tool, so the reviewer cannot start other agents.
- Consequence: the reviewer cannot run `git diff` or tests. It reviews current file contents and must be given a diff or test output when those matter; it is told to say what it could not verify.

### Codex 0.171.0-alpha.13.2

- Roles are discovered from `~/.codex/agents/**/*.toml` (`agent-roles/src/loader.rs`); multi-agent spawning is enabled in the user config.
- A spawned role inherits the parent turn's sandbox, approval policy and cwd (`core/src/agent/child_config.rs`). A role file cannot set `sandbox_mode`. Read-only is therefore an OS-level guarantee only when the parent session is read-only; from a writable session it rests on the role's instructions.
- A role may only disable features. The role disables `apps`, `plugins`, `memories` and `request_permissions_tool`: no connector or plugin tools (no external communication through them), no persistent memory, no permission-escalation requests.
- The shell is kept: this Codex version has no stable non-shell file-reading tool, so disabling the shell would blind the reviewer.
- The spawn tool cannot be disabled by a role; "do not spawn agents" is instructional.
- Verified with `codex exec --sandbox read-only` in a disposable git repository: the declared role spawns, reads the shared skill (quoted its first heading), runs `git diff` and returns the required structure. It declined to attempt writes per its instructions, so enforcement was verified separately: `codex sandbox` with `sandbox_mode=read-only` ran `git diff` but denied a file write ("Operation not permitted"); the same write succeeded under `workspace-write`.
- Tools still visible to the role despite the disabled features: web search (`web__run`), the user's `node_repl` MCP server, image generation, goal tools and the multi-agent tools (`spawn_agent`, `send_message`, ...). A role cannot remove these, so "no web access" and "no further agents" are instruction-only in Codex. App and plugin connectors (e.g. messaging, calendar) did not appear.

## Behavioural evaluation (Claude Code, headless, clean temporary directories)

- All ten skill fixtures were run twice (original and revised description). The skill was registered in every session but was never loaded automatically: the model answered these short, self-contained advisory prompts without invoking it. Automatic activation is therefore not demonstrated.
- The un-skilled baseline already met most fixture expectations (purpose gap in 02, root cause in 03, bounded ownership in 09, authorised repair in 08, proportion in 01). The fixtures do not yet discriminate between skill and baseline; they are regression checks, not evidence of added value.
- With explicit invocation (`/system-integrity`), outputs consistently stated the reviewed state and what could not be verified, marked findings material or optional, and avoided a plausible secondary over-correction in 03. The difference is discipline and structure rather than different defects.
- The description was revised toward trigger phrases (reviewing, merging, fixing defects, designing what others rely on). This did not change activation in the re-run.

## Activation (user-level instruction)

Description-based activation was not observed (see above), so a one-line instruction was added to `~/.claude/CLAUDE.md` (new file) and `~/.codex/AGENTS.md` (previously empty): apply the skill to consequential designing, implementing, reviewing or evaluating; scale scrutiny; never spawn the reviewer automatically.

Verified in fresh headless sessions on disposable git repositories (one run per case, traces inspected; the skill counts as loaded only when the trace shows a `Skill` call for Claude Code or a read of `system-integrity/SKILL.md` for Codex):

| Case | Claude Code | Codex |
|---|---|---|
| Trivial: fix a README typo | Not loaded; Read + Edit; one-line answer | Not loaded; edit + diff check; one-line answer |
| Review a symptom-level fix of a shared calculation | Loaded; root cause and all consumers identified; not ready to merge | Loaded; root cause and all consumers identified; not ready to merge |
| Add retry logic to a payment call | Loaded; idempotency keys added and the unconfirmed provider support escalated | Loaded; idempotency keys added and tested, but the summary claims duplicates are prevented without flagging that provider support is unconfirmed |

No reviewer agent was spawned in any run.

## Limitations

- One run per case per tool: activation is demonstrated, not measured. Real project work is the intended evaluation.
- The Codex payment run shows the skill loaded does not guarantee every escalation is made; the outcome still needs human review.
- Fixtures do not yet discriminate skill value from baseline behaviour; deliberately not expanded in v1.
- Codex app/IDE and Claude Code IDE sessions were not tested; only the headless CLIs.

## Acceptance

Accepted after independent Codex review (v1). Post-review clarification: the Codex reviewer's description now states that it is read-only by instruction and enforced at filesystem level only when the parent session's sandbox is read-only.

## Codex CLI version discrepancy

Verification used the Codex CLI bundled with VS Code extension `openai.chatgpt-26.1120.50957` (`codex-cli 0.171.0-alpha.13.2`), invoked by path. No `codex` is on `PATH`; fourteen extension builds are installed side by side (`0.153.0` to `0.171.0-alpha.13.2`), so the version that runs depends on which extension or app launches it, and a reviewer may observe a different version. The role-loading, symlink and sandbox-inheritance findings above were verified only on `0.171.0-alpha.13.2` and source commit `d42056091a`; re-check them if a different build is in use.
