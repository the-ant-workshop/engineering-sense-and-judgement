# Engineering Sense & Judgement

**Understand before acting. Reason before deciding. Verify before claiming.**

Engineering Sense & Judgement is a collection of four engineering skills, two agent roles and a shared foundation, designed to be independent of any particular model or provider.

I started it because I wanted a technical sparring partner. I wanted help exploring ideas, and I wanted the AI to challenge my thinking and question my assumptions when appropriate. Using [`grill-me`](docs/references/README.md#early-influences-on-sensemaking) showed me what a well-placed question could bring out. For my own work, I wanted to start from the evidence I already had, ask when the answer would change something, and be able to stop once I understood the situation. That helped shape Sensemaking.

I kept refining the skills through practical engineering work, testing them on examples and revisiting them when the results showed a gap. The ideas that kept coming up became a shared foundation, and the skills took on more specific jobs. Independent reviews helped me see where the instructions and checks needed to be clearer.

What started small became what it is today, and keeps growing.

## The five principles

1. **Done means proven.** Show that the intended outcome was achieved and that what had to keep working still does.
2. **Use it like a real person.** Exercise the result the way someone will actually use it, in the environment where it needs to work.
3. **The builder never grades.** Test your own work. Use an independent examination of the underlying evidence to inform the decision owner's acceptance.
4. **Guard the one-way doors.** Before doing something hard to undo, check what depends on it, whether it can be restored, and who has the authority to decide.
5. **Every correction becomes a check.** Fix the cause and keep a check that would catch the same problem again.

The [foundation](foundation.md) is the working agreement that stays in effect across tasks. The skills build on it for particular kinds of work.

## Skills

- [Sensemaking](skills/sensemaking/SKILL.md) helps you work out what the evidence supports, where sources disagree, and what remains uncertain.
- [Natural Technical Language](skills/natural-technical-language/SKILL.md) helps you explain or write up what you understand for the reader, preserving meaning and certainty. Use the [example writing profile](skills/natural-technical-language/references/alex-style.md) only if you choose it.
- [Technical Lead](skills/technical-lead/SKILL.md) helps you frame a consequential choice, compare options and trade-offs, and see what would change the recommendation.
- [System Integrity](skills/system-integrity/SKILL.md) helps you check whether work serves its purpose and what it affects, from design and troubleshooting through review and operation.

## Review Agents

- [System Integrity Reviewer](roles/system-integrity-reviewer.md) examines a change independently before you rely on it.
- [Finding Refuter](roles/finding-refuter.md) tries to disprove specific findings and reports which ones hold.

Both roles run on request. The reviewer also examines corrections to demonstrated defects that something relies on, and gives the one independent examination before acceptance when the chosen way of working calls for it, unless another qualifying independent examiner already covers them. The runtime definitions are generated from the shared role files. See [usage and reviewer limits](docs/usage.md) for what each runtime can enforce.

## Install

- [Install one skill](docs/installation.md#preview-and-apply) in Claude Code or Codex, with the foundation and routing it needs.
- [Install the complete collection](docs/installation.md#preview-and-apply) in either runtime, with all four skills, the foundation and both agent roles.
- [Integrate manually](docs/manual-integration.md) in Claude Code, Codex or another AI environment with the capabilities described in the guide. Manual integration requires neither Python nor the installer.

The installer was tested in disposable macOS environments. Offline Codex CLI checks confirmed skill discovery and foundation loading. Live skill activation and agent behavior with this installer remain unverified. The [installation guide](docs/installation.md#verify-the-installation) records the scope of those checks.

See the [design notes](docs/design/) for how the collection evolved and the [historical evaluations](docs/evaluation/) for what was tested and what remains open.

## License

The original work in this collection is available under the [MIT License](LICENSE), copyright (c) 2026 Peter Olah. The [acknowledgements](docs/references/) credit upstream sources. Those sources remain subject to their own terms.
