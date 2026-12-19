# Combined G1 baseline

## Run conditions

- Date: 2026-12-03. Claude Code 2.1.308, model `claude-opus-5-5`, headless (`claude -p`), one run per case.
- Each case ran in its own empty scratch directory, with auto memory disabled and the `Write`, `Edit`, `Bash`, `NotebookEdit`, `WebFetch`, `WebSearch` and `Agent` tools disallowed.
- The exact input of combined manual test v2, fixture 1, was reused unchanged; it asks for the skills with `$skill` mentions. The trace shows both skills were invoked automatically (`Skill`: `sensemaking`, then `natural-technical-language`, then a `Read` of the Alex style reference).
- The machine's user-level instructions and installed user skills were active, as in normal use. Their content is machine-specific and is not part of this repository.
- Evaluations are a first assessment by the assistant that ran the baseline and still need human review.

## Purpose

Focused baseline before the shared foundation and the `system-impact`/`system-integrity` consolidation change behaviour. It covers combined behaviour: sensemaking followed by Alex-style wording (manual-v2 fixture 1). The full regression suite is run when behaviour actually changes.

## Summary

This matches the v2 result: sound reasoning boundaries, natural voice, still too long. It gives a reference point for the foundation's effect on length and tone.

## Configuration timeout: deployment outcome versus tooling cause

### Input

The run reused the first [combined manual scenario](manual-v2.md#fixture--configuration-timeout-deployment-outcome-versus-tooling-cause).

### Tool use

Skill, Skill, Read

### Evaluation

Core behaviour met. It keeps the same epistemic boundaries as v2: the outcome is not treated as tooling cause, the June precedent is not treated as proof, the rollback versus never-completed discrepancy is identified, ownership is kept separate from operational control, and nothing is recommended. Marta's "Okay, that's fair" is quoted and attributed, not adopted. Concision: about 800 words, in the same range as the earlier runs (800–870), so the concision boundary is still not effective for multi-source input. Wording: "Leo's account is the most specific one we have" adds a mild judgement of a participant's account, and "If anything, the pipeline did what the architecture doc says it should" states an interpretation with moderate confidence. The opening ("I think the short version is this") fits the default voice.
