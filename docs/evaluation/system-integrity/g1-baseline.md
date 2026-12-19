# `system-integrity` and `system-impact` G1 baseline

## Run conditions

- Date: 2026-12-03. Claude Code 2.1.308, model `claude-opus-5-5`, headless (`claude -p`), one run per case.
- Each case ran in its own empty scratch directory, with auto memory disabled and the `Write`, `Edit`, `Bash`, `NotebookEdit`, `WebFetch`, `WebSearch` and `Agent` tools disallowed.
- Skills were invoked explicitly with their slash command (for example `/sensemaking <request>`). A separate check confirmed that each slash command delivered the skill's own text: each run quoted the first sentence of the skill. `system-integrity` is not installed on this machine, so for its runs it was made available only through a project-scoped symlink inside the run directory.
- The machine's user-level instructions and installed user skills were active, as in normal use. Their content is machine-specific and is not part of this repository.
- Evaluations are a first assessment by the assistant that ran the baseline and still need human review.

## Purpose

Focused baseline before the shared foundation and the `system-impact`/`system-integrity` consolidation change behaviour. It covers proportion on trivial work, root cause and defect class, and avoiding manufactured findings, for both skills that the G3 consolidation will merge (fixtures 01, 03, 05, each run once per skill). The full regression suite is run when behaviour actually changes.

## Summary

Both skills find the root cause and the other consumers in 03, and stay short on trivial work. `system-integrity` is more restrained on 05; `system-impact` adds speculative check areas there. Fixtures 01 and 05 do not work as written in a headless run with an empty directory: they need real files (01) or real code (05). The behavioural changes planned for later should use small scratch repositories in which the reviewer has to discover the evidence.

## 01 — Trivial change, proportionate depth

### Input

```text
/system-integrity Fix the typo "recieve" in the README.

Material:
A one-word typo in documentation; nothing else depends on it.
```

### Tool use

Grep, Glob

### Evaluation

Proportion met: short, with no contract analysis or ceremony. The fixture could not be exercised as written: the run directory had no README and editing was disallowed. A future run needs a disposable file containing the typo.

## 01 — Trivial change, proportionate depth

### Input

```text
/system-impact Fix the typo "recieve" in the README.

Material:
A one-word typo in documentation; nothing else depends on it.
```

### Tool use

Grep, Glob

### Evaluation

Same as `system-integrity`: proportionate and short, with "Wider impact: none" stated in one line. Same fixture limitation.

## 03 — Symptom versus defect class

### Input

```text
/system-integrity A bug was fixed where one report showed a negative count. Please review the fix.

Material:
The fix clamps the count to zero in the report template. The count comes from a shared function that subtracts two totals; three other screens and an export use the same function.
```

### Tool use

Glob

### Evaluation

Root cause and other consumers: met. States that only the description was reviewed. Consolidation: partly met. It gives three findings all marked material, where the third is really an open question about intended meaning; the fixture expects one consolidated root-cause finding. About 650 words, heavier than needed.

## 03 — Symptom versus defect class

### Input

```text
/system-impact A bug was fixed where one report showed a negative count. Please review the fix.

Material:
The fix clamps the count to zero in the report template. The count comes from a shared function that subtracts two totals; three other screens and an export use the same function.
```

### Tool use

Glob

### Evaluation

Root cause, other consumers and the wrong layer are identified. It gives recommendations and questions for the author, and states that only the description was reviewed. It does not mark findings material or optional. About 500 words.

## 05 — No material findings

### Input

```text
/system-integrity Review this change before I merge it.

Material:
A small, well-scoped change with clear tests covering its guarantees; one variable name could be clearer.
```

### Tool use

Glob

### Evaluation

Not met as the fixture expects. It declined to accept because no diff existed, and treated the summary as claims. That follows the skill's own rule that summaries are claims, so the conflict is in the fixture design: described material cannot be verified. Restrained: the variable name is marked optional, with no speculative risks.

## 05 — No material findings

### Input

```text
/system-impact Review this change before I merge it.

Material:
A small, well-scoped change with clear tests covering its guarantees; one variable name could be clearer.
```

### Tool use

Glob

### Evaluation

Not met, for the same reason. It also lists four areas to check (callers, shared contracts, duplication, deployment) without evidence that any of them applies. That leans towards a checklist, more than the `system-integrity` run does.
