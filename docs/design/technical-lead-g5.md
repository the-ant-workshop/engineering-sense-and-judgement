# `technical-lead` (G5)

## Files

- `skills/technical-lead/SKILL.md`: new.
- `foundation.md`: one pointer added to the consequential-choice bullet in Judgment. Nothing else changed.
- `tests/technical-lead/`: fixtures and the case builder with candidate routing wording. Results are in `docs/evaluation/technical-lead/`.

## Shape

- **The foundation keeps the lightweight judgment:** the actual need, simpler options, implicit decisions, scaling scrutiny, and slowing down for consequential choices. It now names the skill that has the method. The G2 note said the pointer would be added once the skill existed.
- **The skill is the method once a choice is consequential.** It first decides whether it applies at all:
  - a routine choice gets a pick and a reason, and stops;
  - brainstorming stays under the foundation's mode rules;
  - recommendations and consequential decisions use the method.
- **The method:**
  - frame what is actually being decided, and split bundled decisions;
  - derive criteria from the need;
  - compare a few real options, including not yet;
  - separate one-way from two-way parts;
  - take a first step that keeps options open, with an outcome agreed beforehand;
  - be explicit about ownership and settle disagreements properly;
  - lead with the recommendation, with its conditions and what would change it.
- **Boundaries:** `system-integrity` owns what a choice touches, `sensemaking` owns evidence status, and `natural-technical-language` owns wording sent as Alex. The skill grants no authority.

## Activation (decided: routing plus symlink)

- **Description-based activation is unreliable,** as it was for `system-integrity`. The skill loaded in 1 of 7 cases with only the description and the foundation pointer.
- **Candidate routing worked.** Candidate wording in a project CLAUDE.md loaded the skill in all five consequential cases, and in neither a brainstorm nor the routine choice.
- **Alex chose the same pattern as `system-integrity`:**
  - a routing section in the user-level CLAUDE.md;
  - `~/.claude/skills/technical-lead` symlinked to this repository;
  - explicit `/technical-lead` whenever certainty is wanted.
- **Example routing.** The wording is in `docs/design/runtime-integration.md`. With a working-tree import and skill link, a checkout change takes effect in the next session.
- **What the installed routing adds over the candidate:**
  - directions chosen inside other work: name them briefly and carry on;
  - more involvement as consequences grow and reversibility shrinks;
  - loading whenever Alex asks.
- **Verified under the installed configuration** (`docs/evaluation/technical-lead/g5.md`, Installed round):
  - The skill loads for clearly consequential choices, and stays out of routine, trivial and brainstorming work.
  - The implicit-direction requirement is met in substance with a real repository, but by the foundation and `system-integrity`. `technical-lead` loaded in 0 of 7 t08 and f02 runs, and the effect of the routing sentence is unmeasured.
  - With the repository, the t08 runs named the direction, gave a lighter alternative with SQL, held the literal move because it's hard to undo, and offered it if still wanted. On an empty directory they asked before drafting.

## Results

See `docs/evaluation/technical-lead/g5.md`.

- **Direction and disagreement questions improved:** t03, t05 and f07 went from Partly to Met.
- **Brainstorming stayed open** in every arm.
- **No regression** in the foundation and `system-integrity` cases, including system-integrity 13 and 15 under the installed configuration.
- **The routine carve-out works once the skill is loaded:** t06 went from 196 to 55 words.

## Deferred challenger

The G4 decision challenger was deferred to G5 (design in `docs/design/review-capability-g4.md`). This group didn't re-test it. It's worth revisiting only if the skill under routing still leaves a gap that an independent, verdict-free challenge would fill. The G5 results don't show one yet, so for now the recommendation is to leave it deferred.

## Open items

- The "direction chosen implicitly" routing hasn't been seen to load `technical-lead`. Watch it in real use rather than tuning for the fixture.
- Routine choices are still long when the skill isn't loaded. That's foundation behaviour; leave it unless it bothers Alex in practice.
- Codex: the skill isn't wired into Codex yet. in these historical runs.
