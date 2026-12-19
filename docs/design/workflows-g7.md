# Workflows and invocation (G7)

## Finding

Representative scenarios (brainstorming, an architecture decision, PR review, finding refutation, troubleshooting, an unfamiliar topic, mentoring another engineer) behave well under the installed configuration with no workflow files, extra skills or agents. Two runs each; results in `docs/evaluation/workflows/g7.md`. So G7 adds no orchestration.

## How things are invoked today

| Need | Automatic | When you want certainty |
|---|---|---|
| Everyday technical work, explanations, mentoring | The foundation, always on | — |
| Consequential decisions | `technical-lead` through user-level routing: 5 of 5 consequential cases in G5, 2 of 2 in G7 | `/technical-lead` |
| Review, troubleshooting, change consequences | Routing names `system-integrity`, but it loaded in none of the six G7 review, refutation and troubleshooting runs. The behaviour still mostly held through the foundation. | `/system-integrity` |
| Wording sent as Alex | Expected from its description, not observed unprompted: G7 didn't test it, and the G1 automatic load came from a prompt that named it | `/natural-technical-language` |
| What the evidence establishes | — | `/sensemaking` |
| Independent review, refuting findings | Not demonstrated: no session delegated on its own in G4 or G7 | Ask for `system-integrity-reviewer` or `finding-refuter` by name, or use the isolated `dontAsk` launch below |

## Agent security boundaries (unchanged from G4)

- **Tools:** the reviewer and refuter have `Read, Grep, Glob` only. No write, shell, web, MCP or agent tools.
- **As a subagent of an auto-mode session, they are not repository-isolated.** They can read anything the session can.
- **The verified boundary is a separate session:** `claude --agent system-integrity-reviewer --permission-mode dontAsk --append-system-prompt-file <repo>/skills/system-integrity/SKILL.md`, run from the reviewed directory. Verified headless only: in G4 with the agent linked into that directory, and after installation with only the user-level definition.
- **No routine or automatic review from privileged sessions.**

## User-level agent discovery

- **Verified from fresh headless sessions in a disposable directory**:
  - Both agents are discovered: a fresh session's start-up event listed both (observed, not kept in the records), and both were called successfully by `subagent_type`.
  - As subagents, each has `Read, Grep, Glob` plus the harness's `SubagentHandback` for returning its report, and both quote the `system-integrity` skill, so the preload works.
  - As subagents under auto mode, the reviewer read a sentinel file outside the target without a prompt. This is the G4 limitation, unchanged.
  - `claude --agent system-integrity-reviewer --permission-mode dontAsk --append-system-prompt-file ...` from a directory without any `.claude` folder resolves the user-level definition: the session's tools are exactly `Read, Grep, Glob`, and the skill text is present. Reading and globbing the outside sentinel were both denied.
- **Not changed:** agent permissions, tools, hooks and routing.
- **Invocation stays as it was: explicit.** Both descriptions say to use the agent only when asked, and G4 ruled out automatic reviews from privileged sessions, because a subagent under auto mode reads whatever the session can (the sentinel record shows it). No session delegated on its own in G4 or G7. That fits the descriptions; it says nothing about whether automatic delegation would work. Automatic recognition where appropriate is still wanted, but it means changing the descriptions and revisiting the G4 decision, so it waits for evidence from normal use. Ask by name when certainty matters.
- **Inferred, not observed:** that the `dontAsk` session took the definition from `~/.claude/agents`. Nothing else on the machine defines the agent, and G4 showed an unknown agent name aborts the session.
- **Still untested:** interactive `dontAsk` sessions, and a trusted repository's own allow rules widening what the `dontAsk` launch can read.

The implementation checkpoint records a separate independent review using the installed reviewer in a `dontAsk` session. Its findings were corrected and rechecked before integration. The scenario judgments in the linked G7 results are the builder's assessments.
