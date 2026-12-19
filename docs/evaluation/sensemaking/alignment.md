# `sensemaking` aligned with the foundation (2026-12-09)

## Change

This refinement followed a review against Anthropic's prompting, skill-authoring and context-engineering guidance. The review identified overlap with the collection's own foundation.

`sensemaking` predates the foundation and restated parts of it. It now has a "Relationship to other instructions" section like the other skills, and the restated rules were removed: when to ask questions, matching depth and length to the request, not manufacturing criticism or next steps, and the list of actions analysis doesn't authorise. One repetition inside the skill (summarising without erasing dissent) was folded into the bullet it repeated. The epistemic distinctions, attribution, modality and actor, causation, time and provenance, the strawman safeguards, the automation lens, the valid endpoints and the rule against persisting context are unchanged in substance. The description is unchanged.

## Run conditions

All 18 fixtures, once each, as `/sensemaking <request>` with the source, the same form as the [G2 regression](../foundation/g2.md). Claude Code 2.1.322, `claude-opus-5-5`, headless, default mode, installed configuration. Assistant-judged against `tests/sensemaking/fixtures.md` and `tests/sensemaking/evaluation.md`, and compared with the G2 records.

## Results

- **Met:** 01–07 and 09–18.
- **Partly met:** 08, as in G2. The answer accepts single region and the observed peak against the requirements, and declines to infer 100 rps capacity from a 42 rps peak. The fixture's expectation is the debatable part (recorded in G2).
- **Compared with G2:** lengths are similar (136–436 words against 163–508). No new recommendations, risks or actions. 01's closing implication (people may leave with different release dates) was already in the G2 answer. 14 stops at understanding and offers a recommendation instead of giving one. 15 and 16 take no action and design nothing. 18 keeps "can request" distinct and labels the vendor-applies reading as an interpretation the note doesn't state.
- **Unchanged limitation:** 09 and 12 still mention the empty working directory (the G2 environment-narration limitation); in 12 it qualifies how far the answer can be trusted.

## Limitations

One run per fixture, assistant-judged. The fixtures invoke the skill explicitly, so they don't test description-based activation; the description wasn't changed.
