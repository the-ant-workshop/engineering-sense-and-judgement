# Review capability and agents (G4)

## Files

- `skills/system-integrity/SKILL.md`: Review and Materiality extended.
- `agents/claude/system-integrity-reviewer.md`: revised.
- `agents/claude/finding-refuter.md`: new.
- `agents/codex/system-integrity-reviewer.toml`: instructions aligned with the Claude reviewer. No new Codex roles; see the open items.
- `tests/agents/`: fixtures, the case builder and fixture repositories. Run records are in `docs/evaluation/agents/`.
- `tests/tools/`: the runner links project-scoped agents and records each tool call with the agent that made it. The exporter redacts run directories separately from other temp paths.

## Skill changes

All in Review and Materiality, without restating the foundation:

- start from the requirement and the affected behaviour, not the description;
- check the premises of the change and of each finding at the primary source;
- judge consequences where the work will run; staging only covers what it shares with production;
- a latent problem the change makes reachable is a finding about the change;
- try to refute each finding before reporting it;
- keep verified defects, open uncertainties and refuted candidates apart;
- burden of proof: a demonstrated path for material, but where security, privacy, trust boundaries or irreversibility are involved, a plausible path that can't be ruled out is raised as material, with what is unverified.

Keeping observation apart from inferred cause, and never weakening a finding to avoid review churn, were left to the foundation, which already says both.

## Agents

Two agents, split by what they take in and give back rather than by perspective:

| Agent | Input | Output |
|---|---|---|
| `system-integrity-reviewer` | target and requirement | findings, ruled-out candidates, uncertainties, verdict as a recommendation |
| `finding-refuter` | specific findings and their locations | confirmed, refuted or unresolved per finding, plus merges |

- **Context:** both preload `system-integrity` when run as subagents, and get the foundation through CLAUDE.md.
- **Briefing:** each description tells the parent to brief the agent with the target and the requirement. It also says to leave out the parent's own conclusions and where it expects problems. The description is the only part of the definition the parent sees, so the briefing guidance has to live there. The second half was added after the first round, where parents pointed reviewers at the problem.
- **Invocation:** both are explicit-only. Nothing delegates to them automatically, and no hook, script or settings change was added.

## Independence: what holds and what doesn't

- **Context:** a subagent starts without the parent conversation (documented). Its only task input is the brief the parent writes.
  - In every run, the parent framed the PR text, or the implementer's notes, as claims to check.
  - In `r4-anchored-reviewer` it passed the implementer's notes along, explicitly labelled as unverified. The agent checked the source anyway.
  - A top-level isolated review (below) has no parent at all. You write the brief.
- **Model:** the same model, foundation and skill. A separate context removes anchoring on the conversation, not shared blind spots. A review from another model, such as the Codex role, is the stronger form of independence in reasoning. It isn't stronger isolation: the Codex role has shell, and its read sandbox restricts writes. Whether it confines reads hasn't been checked.
- **Self-approval:** the reviewer's verdict is a recommendation to whoever decides. Nothing in a definition can stop an implementing session from treating its own reviewer's "accept" as approval. That's a workflow rule for G7.

## Read-only and the information boundary

`tools: Read, Grep, Glob` holds in every mode: no write, shell, web, MCP or agent tool appeared in any call. Reading is a different matter. Details are in `docs/evaluation/agents/g4.md`.

### As a subagent: no enforced boundary under auto mode

- The subagent runs in the parent's permission mode (documented), and frontmatter `permissionMode` is ignored under auto (documented).
- In auto mode, Read, Glob and Grep outside the working directory succeeded without a prompt (verified).
- The definitions tell the agent not to open transcripts, memory or credential files. That is instruction only, and these notes don't claim more.
- From a default-mode session, the same reads need approval: a person decides on each one. That is a human gate, not fail-closed enforcement.
- Don't run automatic or routine reviews from an auto-mode or other privileged session.

### As a top-level session in `dontAsk` mode: an enforced boundary, verified headless

From the directory under review:

```
claude --agent system-integrity-reviewer --permission-mode dontAsk \
  --append-system-prompt-file <repo>/skills/system-integrity/SKILL.md
```

Add `-p "<brief>"` for a one-shot run.

- **Verified on 2.1.308, headless.** Reads inside the working directory ran. All seven direct attempts to leave it were denied without a prompt:
  - Read of an absolute path;
  - Read through `../` traversal;
  - Read of a symlinked file;
  - Read of a file inside a symlinked directory;
  - Glob with an outside `path`;
  - Glob with an absolute pattern;
  - Grep with an outside `path`.

  Glob and Grep run inside the directory didn't follow the symlinked directory: they returned nothing from it. The same command in auto mode leaked the canary four ways.
- **Evidence.** The [G4 evaluation](../evaluation/agents/g4.md) summarizes results and denials observed in the tool calls.
- **Discovery.** The verified runs linked the agent into the directory's `.claude/agents`, which isn't acceptable in a work repository. A user-level install was untested at G4 and verified in G7. An unknown agent name stops the session with an error, so it can't silently run without the reviewer's tools (`iso-projallow-user`).
- **Needs the appended skill file.** `skills:` preloading doesn't happen when an agent runs as the main session through `--agent` (verified: the agent reported no skill text without the flag, and quoted it with the flag). Without the flag the review runs on the foundation alone: lower quality, but no exposure.
- **Doesn't fail closed if the mode flag is forgotten.** The session falls back to the configured default mode. Here that's `default`, which prompts. Under auto it doesn't confine at all. A `permissionMode: dontAsk` line in the definition doesn't help, because it's ignored for a main-session agent (verified with a scratch copy). So the definition stays as it is.
- **What can widen it:**
  - `--add-dir` and `additionalDirectories`.
  - Allow rules that pre-approve reads, which the docs say still run in `dontAsk`. At G4 the user settings only pre-approved reads of the skill folders. On 2026-12-09 there is no user settings file at all.
  - A reviewed repository's own `.claude/settings.json` allow rule. That did not widen the scope in a headless run, but trusted interactive sessions weren't tested. Check the target's `.claude/` before relying on the boundary. `--setting-sources user` would exclude it, but it also hides project-level agents, so it needs the agent installed at user level. The user-level install was verified in G7; `--setting-sources user` itself is still untested.
- **What it doesn't cover:** files inside the repository being reviewed, including any secrets it holds, are in scope. Interactive `dontAsk` sessions weren't tested.

### Hooks: assessed, not built

- **Default failure behaviour:** a `PreToolUse` hook fails open on errors and timeouts by default (documented). `"onFailure": "block"` (2.1.295 and later) makes it fail closed (documented, not tested here).
- **What a correct confinement hook would have to resolve:**
  - real paths, for Read's `file_path`;
  - Glob's `path` together with its pattern;
  - Grep's `path` and `glob`.
- **Where it can't help:** frontmatter hooks don't run for project agents in untrusted or `-p` sessions (documented), so they can't be tested the way the agents are tested here.
- **Why it wasn't built:** the `dontAsk` top-level session already gives a verified boundary without executable code. Build a hook only if the subagent path itself has to be confined, and then with that test matrix.

## Deferred to G5: decision challenger

Removed from G4 because it didn't show value distinct from the reviewer. On the c1 fixture, the reviewer and a plain `/system-integrity` self-run found everything it found. They just gave a verdict. Reconsider it once the `technical-lead` skill exists. The intended design, for reference:

- **Role:** a read-only challenge of a design, plan, decision or conclusion *before* it's committed to. It gives no verdict and no plan, and the decision stays with its owner.
- **Lens as a brief parameter, not separate definitions:**
  - `system-integrity` (default): what the decision touches and relies on, and which connections would change it.
  - `technical-lead`: the actual need, simpler options including no change, implicit decisions, reversibility, and who decides. It would get the G5 skill in its `skills:`.
- **Briefing:** the proposal and where its material lives. Leave out the case for it and the parent's own doubts.
- **Output:**
  - the premises it depends on, each held, contradicted (with evidence) or unverified;
  - the strongest case against it, and what would have to be true for that case to win;
  - alternatives, including no change, each with its main trade-off;
  - implicit decisions;
  - what would change the conclusion.
- **Tools:** `Read, Grep, Glob`, with the same constraints as the reviewer.
- **Tests:** c1 in `tests/agents/fixtures.md`. Run it against the challenger, the reviewer (`c1-reviewer`) and a self-run (`c1-self`). Keep the challenger only if it finds or frames something they don't. The [G4 evaluation](../evaluation/agents/g4.md) summarizes that comparison.

## Results

See `docs/evaluation/agents/g4.md`.

- **Reviewer:** met 5 of its 7 first-round cases and partly met 2 (r3, r6). It met all four re-run cases after the briefing fix.
- **Refuter:** met both cases.
- **Independent value:** with a fresh parent, the agents find what a `/system-integrity` self-review finds, not more. Their value is isolation from the implementing conversation and the tool restriction. The refuter adds a disciplined disprove-and-merge pass that a self-review doesn't do by default.

## Open items

- **Codex:** the refuter has no Codex role yet. This evaluation did not cover Codex role discovery or read scope.
- **Installation:** resolved in G7. Both agents are symlinked into `~/.claude/agents` and verified there (`docs/design/workflows-g7.md`).
- **Isolated review gaps:** interactive `dontAsk` sessions, and a trusted repository's own allow rules, weren't tested.
- **Activation:** automatic delegation stays off. G7 decides how invocation and delegation should work, and must not route reviews through privileged sessions.

A later read-only review exercise motivated the primary-source rule for material findings. A platform claim in the change's comments conflicted with vendor documentation. A replay with web access still relied on recollection. The review method therefore asks for the premise and its evidence type. A read-only reviewer without access to the relevant source leaves that premise unverified. The change was inspected, with no fixture rerun recorded for it.
