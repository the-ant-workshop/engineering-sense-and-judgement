# Foundation v1 implementation note

This note describes historical routing. The current [Natural Technical Language skill](../../skills/natural-technical-language/SKILL.md) applies a style profile only when explicitly selected.

## Files

- `foundation.md`: the always-on working agreement.
- `tests/foundation/fixtures.md` and `tests/foundation/evaluation.md`: ten discriminating fixtures, each run with and without the foundation.
- `docs/evaluation/foundation/g2.md`: the comparison and the full regression with the foundation installed.
- `docs/design/runtime-integration.md`: what each runtime supports, what was verified, and the open Codex questions.
- `README.md`: Foundation and Installation sections, replacing an install description that no longer matched any machine.

Machine integration (not in this repository): the user-level `~/.claude/CLAUDE.md` now starts with `@<repo>/foundation.md`, followed by the machine-specific `system-impact` routing. The code-comment rule that used to live there moved into the foundation word for word.

## Design choices

- The foundation holds what has to apply even when no skill triggers. The `system-integrity` v1 evaluation showed that description-based activation is unreliable, so skills add depth but don't carry always-on behaviour.
- **Technical Lead and Mentor are layered.** Their lightweight, always-present parts (actual need, implicit decisions, consequential-choice cue, building on existing knowledge, mentoring others without steering) live in the foundation. Their deeper techniques come later as skills.
- **Writing to Alex and writing as Alex are kept apart.** "Talking with Alex" governs replies. Text that goes out under his name routes to `natural-technical-language` and its Alex style reference, which stay unchanged. A few voice traits overlap on purpose. If they ever disagree, the style reference wins for text sent as Alex.
- **Generic working principles from one machine's feedback memories are included in sanitised form:** verify premises at the source, follow existing conventions first, security over review churn, respect others' ownership, draft rather than post, and no AI attribution. Project-specific memories stay where they are.
- **Agent-to-agent output is a structured evidence record.** Anything addressed to Alex follows the foundation.
- **No references to skills that don't exist yet.** The consequential-choice cue describes the reasoning; the pointer to a `technical-lead` skill is added when that skill exists.

## Runtime verification (Claude Code 2.1.308)

- The user-level `@~/…` import loads in a fresh headless main session, and in a general-purpose subagent, which quoted the foundation's first sentence without using tools.
- The built-in Explore and Plan agents skip CLAUDE.md by documented design, so they don't receive the foundation.

## Refinement during development

The first comparison showed that "short by default" didn't bite: an open one-line question got about 440 words both with and without the foundation. The "Talking with Alex" bullet was made concrete: a direct view in a few sentences plus what would change it, and depth offered rather than front-loaded. A re-run of three cases gave 242 words for that question, without losing the need, no-change and trade-off content in the other two.

The full regression was then judged by a separate read-only evaluator. No existing fixture regressed from Met. It found two problems the foundation had introduced:

- **Environment narration and disclaimers:** "say what you checked" produced narration of the environment and "I didn't do X" disclaimers in a third of the answers.
- **Doubt without a basis:** sensemaking 08 moved towards doubt the evidence didn't support.

The evidence section was narrowed (mention unverified points only where they change how far the answer can be trusted, and don't narrate the environment) and given a counterweight (say plainly when the evidence supports a conclusion). A targeted re-run confirmed both fixes. Details are in `docs/evaluation/foundation/g2.md`.

## Limitations

- One run per case, so variance between runs is not measured.
- Fixtures ran headless in empty scratch directories. Responses note the missing code, which is an artefact of the environment.
- Codex integration is not done here. See `docs/design/runtime-integration.md`.
