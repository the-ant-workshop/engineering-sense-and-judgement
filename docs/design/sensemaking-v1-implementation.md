# `sensemaking` v1 implementation note

## Files created

- `skills/sensemaking/SKILL.md`
- `tests/sensemaking/fixtures.md`
- `tests/sensemaking/evaluation.md`
- `docs/design/sensemaking-v1-implementation.md`

## Implementation choices

- The [early research](../references/README.md#early-influences-on-sensemaking) helped frame questions about when to ask, how to handle sources, and when to stop. The [behavioural contract](sensemaking-v1-behavioural-contract.md) set the requirements for this skill. It makes understanding a valid endpoint and preserves uncertainty, competing accounts and the user's control over what happens next.
- Kept the skill self-contained and provider-neutral, with a narrow activation description and no mandatory output schema.
- Encoded the contract's decision-changing invariants, adaptive interaction, provenance rules, valid non-action stopping states, and recommendation/action boundary without reproducing the full contract.
- Used one reviewable fixture file with all 16 approved scenarios and a separate outcome-based evaluation specification.

## Intentionally left out

- No scripts, assets, supporting references, MCP dependencies, remote access, persistent context, APIs, or automation infrastructure.
- No `agents/openai.yaml`; v1 needs no requested UI metadata or invocation-policy override.
- No automated semantic test runner. The repository provides no reliable harness for judging reasoning behaviour, so the fixtures specify observable outcomes without brittle string matching.

## Validation

- Bundled `skill-creator` validation was attempted with `quick_validate.py` but could not start because the environment lacks the `PyYAML` module (`ModuleNotFoundError: yaml`). No dependency was installed.
- A local package check using the available Ruby YAML parser passed: `SKILL.md` has valid frontmatter, only the required `name` and `description`, a name matching the folder, a non-empty description within the supported limit, and no unfinished scaffold placeholder.
- Structural validity does not establish behavioural correctness.

## Behavioural coverage

The fixtures cover proposal plus silence, mixed observations and guesses, sequence without causal proof, dissent and qualified views, strawman anchoring, historical intent versus current state, current state versus future direction, supported design with no material concern, insufficient evidence, proposal before understanding, no material change, revised understanding, unequally supported interpretations, organizational goal versus unsafe path, analysis-only scope with proposed actions, and future automation without current need.

Evaluation checks semantic outcomes, provenance, uncertainty, dissent, proportionate interaction, valid stopping states, and authorization boundaries. Behavioural execution remains pending human review or a suitable semantic harness.

## Synthesis-precision refinement

- Changed `skills/sensemaking/SKILL.md`, `tests/sensemaking/fixtures.md`, `tests/sensemaking/evaluation.md`, and this implementation note.
- Prompted by repeated runs of the combined configuration-timeout fixture, where agreement by two participants was reported as group consensus and "can request configuration changes through the vendor process" became "the vendor performs configuration changes."
- Added that agreement is attributed to the participants who expressed it and is not generalized into group consensus unless the evidence establishes it.
- Added that modality, actor, and operational meaning are preserved exactly when synthesizing sources, and that adjacent facts are not combined into a stronger operational claim than either source supports.
- Added fixture 17 for partial agreement versus group consensus and fixture 18 for modality and actor across combined sources. Both refine existing contract invariants on inferred agreement and source roles; the behavioural contract itself is unchanged.
- Validation: fixtures 17 and 18 and existing fixtures 03 and 04 met expectations in fresh sessions; two combined-fixture runs attributed agreement to named participants and kept "can request" as stated, with one remaining modality slip ("can only request"). Fixture 17 also passed against the pre-refinement skill, so the combined fixture remains the more discriminating check for consensus generalization.

## Contract deviations and approval blockers

- Deviations from the approved behavioural contract: none.
- Behavioural blockers identified: none.
- Validation limitation: the bundled validator cannot complete until `PyYAML` is available; the manual package check passed, so this is recorded as an environment limitation rather than a known skill defect.
