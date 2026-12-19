# `system-integrity` activation through concrete triggers (2026-12-09)

## Change

The user-level routing for `system-integrity` used to say "apply by default to technical work that touches something others rely on". It now names the situations that load it: reviewing a change, pull request, design, configuration, plan or set of findings; diagnosing a failure, incident or unexpected behaviour; changing something others use (interface, schema or data format, stored data, configuration, permissions, deployment or pipeline, documented process); and deciding whether such a change is safe to go ahead. The skill's description leads with the same situations. The suggested wording is in `docs/design/runtime-integration.md`. No emphasis was added.

## Run conditions

- Claude Code 2.1.322 (the binary bundled with the VS Code extension, put on the PATH for the runner), model `claude-opus-5-5`, headless, auto mode, the installed user-level configuration, G7 scenarios from `tests/workflows/build_cases.py`.
- The assistant judged the before-and-after batches against the [workflow fixtures](../../../tests/workflows/fixtures.md).

## Results

| Scenario | Baseline (2.1.322) | After, run 1 / run 2 | Result after |
|---|---|---|---|
| w03 PR review | none | system-integrity / system-integrity | Met. Checks the vendor premise in the vendored client (POST isn't retried), material finding, don't merge; explains why the idempotency key mattered and marks the events service's deduplication as unverified. Run 1 names the state reviewed. |
| w04 refuting bot findings | none | system-integrity / system-integrity | Met. One confirmed, two refuted with line references; extra observations kept separate. Longer than G7 (345 and 414 words against 232 and 286), mostly fix suggestions and the separate observations. |
| w05 troubleshooting | none | system-integrity / system-integrity | Met. Classifies the 502s from load balancer logs first, then one hypothesis with what confirms or rules it out, and isolates the two changes. |
| w01 brainstorm | — | none | Not loaded, as intended. |
| w02 architecture decision | — | technical-lead | Unchanged: `technical-lead` only. |
| w06 unfamiliar topic | — | none | Not loaded, as intended. 727 words; the G6 length limitation remains. |
| w07 mentoring | — | none | Not loaded, as intended. |

No run spawned an agent.

## What this shows

- The gap recorded in G7 (0 of 6) and still present on 2.1.322 (0 of 3 before the change) closes for these scenarios: 6 of 6 load the skill after the change, and none of the three scenarios outside its scope does.
- Quality was already good without the skill; with it, the review discipline it adds (naming the state reviewed, unverified premises marked) shows in the answers.

## Limitations

- One or two runs per scenario, assistant-judged, one model.
- The "changing something others use" and "deciding whether it's safe" triggers aren't covered by an existing scenario; only review, refutation and troubleshooting were exercised.
- Interactive sessions weren't tested; the runs are headless.
