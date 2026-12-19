# `natural-technical-language` v1 implementation note

This note describes historical routing. The current [Natural Technical Language skill](../../skills/natural-technical-language/SKILL.md) applies a style profile only when explicitly selected.

## Files created

- `skills/natural-technical-language/SKILL.md`
- `skills/natural-technical-language/references/alex-style.md`
- `tests/natural-technical-language/fixtures.md`
- `tests/natural-technical-language/evaluation.md`
- `docs/design/natural-technical-language-v1-implementation.md`

## Key implementation choices

- Kept generic expression rules in a concise, provider-neutral `SKILL.md`; reasoning remains outside this skill's responsibility.
- Routed to the Alex style reference only when Alex-style wording is requested or the text is explicitly professional communication to be sent as Alex.
- Made semantic, epistemic, and emotional preservation the editing boundary, with flexible structure and no mandatory output schema.
- Used manual semantic fixtures and evaluation criteria rather than exact-output assertions.

## Intentionally omitted scope

- No reasoning, recommendation, creative-writing, marketing, persistence, external action, remote access, provider rules, APIs, MCP dependencies, agents, or automation infrastructure.
- No scripts, assets, or `agents/openai.yaml`; v1 needs no deterministic helper, generated asset, requested UI metadata, or invocation-policy override.
- No semantic automation harness because the repository provides no reliable mechanism for evaluating meaning-preserving rewrites.

## Fixture coverage

Thirteen synthetic fixtures cover rough grammar with sound reasoning, preserved uncertainty, restrained positive language, default internal/cross-team voice, minimal editing, concrete technical language, visible thinking evolution, straightforward professional boundaries, recommendations with their reasons, proportional use of structure, external-audience adjustment without semantic drift, evaluative-stance preservation, and meaningful role terminology.

The evaluation checks semantic and uncertainty preservation, evaluative stance, emotional intensity, technical precision and terminology fidelity, disagreement and qualification, editing restraint, register inflation, invention, proportional structure, natural professional tone, default Alex voice, and audience adjustment without semantic drift.

## Audience-voice refinement

- Changed `skills/natural-technical-language/references/alex-style.md`, `skills/natural-technical-language/SKILL.md`, `tests/natural-technical-language/fixtures.md`, `tests/natural-technical-language/evaluation.md`, and this implementation note.
- Clarified that the default and audience-adjusted forms are one voice, not separate personalities: the adjusted form reduces edge, tightens phrasing, and adds slight formality without changing meaning or reasoning.
- `SKILL.md` required one concise routing change so specified external, executive, unfamiliar, or more formal audiences use the audience-adjusted variant.
- Refined fixture 04 to exercise the default internal/cross-team voice and added fixture 11 with the same source for an unfamiliar external audience, allowing direct evaluation of meaning preservation across tone adjustment.

## Precision refinement

- Changed `skills/natural-technical-language/SKILL.md`, `tests/natural-technical-language/fixtures.md`, `tests/natural-technical-language/evaluation.md`, and this implementation note. The Alex style reference did not require modification.
- Added explicit preservation of the source's evaluative stance so polishing does not introduce approval, disapproval, legitimization, dismissal, or another judgment.
- Clarified that near-synonyms must not replace source terminology when they may change scope, responsibility, authority, or technical meaning.
- Added fixture 12 for an incident description that must remain free of added endorsement and fixture 13 for distinct ownership, approval responsibility, and operational-role terminology.

## Endorsement and concision refinement

- Changed `skills/natural-technical-language/SKILL.md`, `tests/natural-technical-language/fixtures.md`, `tests/natural-technical-language/evaluation.md`, and this implementation note. The Alex style reference did not require modification.
- Prompted by repeated runs of the combined configuration-timeout fixture, where the language step described participants' points as "fair," "still standing," or "what matters," and returned long, heavily structured output despite an explicit request for concise text.
- Gave concrete examples of evaluative wording that must not be introduced without source or request support.
- Added that an explicit concise request actively constrains length and structure, without redundant headings, a repeated short version or conclusion, or meta-commentary unless they materially help.
- Added fixture 14 for endorsement of participants' views and fixture 15 for an explicit concise request.
- Validation: fixture 14 and existing fixtures 04 and 12 met expectations, and two combined-fixture runs contained no added "fair," "still standing," or "what matters" endorsement. Combined output remained long (about 800–870 words), so the concision boundary is not yet effective when the language step receives a full multi-source analysis. Fixture 15 output length matched the pre-refinement skill; both versions sometimes dropped the source's "probably," which is pre-existing uncertainty-preservation variation rather than an effect of this refinement.

## Validation

- Bundled `skill-creator` validation was attempted for v1 and re-attempted after the audience and precision refinements with `quick_validate.py`, but could not start because `PyYAML` is unavailable (`ModuleNotFoundError: yaml`). No dependency was installed.
- An equivalent local structural check using the available Ruby YAML parser was re-run and passed: frontmatter parses, uses supported keys, has a valid name matching the folder, contains a non-empty description within the supported limit, and has no unfinished scaffold placeholder.
- The referenced `alex-style.md` file exists, and all 13 fixture headings are present.
- Structural validation does not establish behavioural correctness; semantic fixture execution remains pending human review or a suitable harness.

## Deviations and approval blockers

- Deviations from the requested v1 scope: none.
- Known behavioural blockers: none.
- Validation limitation: the bundled validator remains unavailable until `PyYAML` is present; the equivalent local structural check passed, so this is an environment limitation rather than a known skill defect.
