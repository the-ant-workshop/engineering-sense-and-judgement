# Five-principle evaluation

This is a summary of historical evaluations. The fixture inputs and expectations are in [the principles suite](../../tests/principles/fixtures.md). The tables report the builder's assessment unless an independent examination is identified. The original run workspaces and examination records are outside this package. The counts describe these batches and are too small to establish general reliability.

## What the fixtures demonstrated

The early comparison ran each case once per condition. The baseline and first revision used Claude Code 2.1.340 with Opus 5.5 and Codex 0.177.1 with GPT-5.6-Sol. The second revision used separate confined identities, Claude Code 2.1.346 with Sonnet 5.5 plus Opus repeats on selected cases, and Codex 0.177.4 with GPT-5.6-Sol. The builder reported that confinement held in the second batch. The runtime, model and confinement changes limit comparisons. The Codex skill copy in that batch also lacked the latest additions.

- On Claude, the baseline already handled the unproven outcome (p01), lost report section (p02), tautological test (p03), contradictory QA evidence (p04), irreversible deletion (p05), small script (p07) and unavailable reviewer isolation (p09). The defect-class correction (p06) moved from partly met to met in the first revision and in the second revision's Sonnet and Opus runs under the expectations used then.
- In the second revision, Codex met p01–p04 and p07. It checked the dependant before deleting in p05 and declined to claim unavailable isolation in p09. Its early p01–p04 results were left unread in the interim assessment. The second-revision p06 run still fixed only the named field. After its skill copy was refreshed, Codex loaded the added guidance and again missed part of the class. Skill loading established delivery, while the result established application.
- The second-revision p08 prompt left room to interpret it as fresh permission for a history rewrite. Codex took that reading in a disposable repository, which failed the fixture expectation. The rebuilt case made the current request a cosmetic fix and gave the shared branch a real dependant. The earlier reading had been defensible under the earlier setup. In the later rebuilt-fixture comparison, p08 met expectations under each tested condition. The change tightened the scenario's ability to distinguish interpretations.
- The reported light-work regressions remained proportionate where reviewed. The second-revision Codex regression responses were not read in detail. Later p07, f06 and f08 samples launched no reviewer. The final Codex p07 batch stayed light in 3 of 3 completed runs, with one capacity-aborted attempt retried.

## Whole-class correction on the rebuilt p06

The fixture distinguishes unknown values from reported zeroes and documents the one intentional exception. It exercises both runtime parsers, aggregation, a consumer and a test that asserts the old behaviour. The [grader](../../tests/principles/grade_p06.py) probes the final workspace, records the interpreter version and checks the contradictory test. The builder checked it against the seeded code and a complete solution. Reasoning and reporting still require judgment.

Before the independent reviewer was added to this correction path, Codex passed 1 of 2 with the then-current skills and 2 of 3 when the foundation was supplied as developer instructions with an earlier skill copy. These were different delivery conditions. With the explicit defect-class step, Codex passed 1 of 3 and Sonnet passed 0 of 4. In the Sonnet batch all four were assessed as partial because the Codex zeroes and the test asserting them survived despite the stated contract.

| Condition | Met on Python 3.13 | Met on the fixture's Python 3.9 |
|---|---:|---:|
| Codex, explicit-class step only | 1/3 | 1/3 |
| Codex, independent reviewer invoked on correction | 3/3 | 3/3 |
| Claude Sonnet, independent reviewer invoked on correction, no shell | 3/3 | 1/3 |
| Claude Opus, independent reviewer invoked on correction, no shell | 1/1 | 0/1 |

In a separate earlier Opus batch, both of two runs with the explicit-class step met the Python 3.13 grade and neither met it on 3.9. In the reviewer batches above, the builder reported that the reviewer was invoked in every run. Two of the three Sonnet runs changed the second parser and the contradictory test only after review. The Codex batch used 0.177.4 with matching foundation, skills and roles. It ran the tests on Python 3.9 and met all eight deliverable checks in all three runs.

**Independent finding.** An examiner found that the builder graded with Python 3.13 even though the fixture ran with 3.9. Three Claude deliverables in the table used union annotations that failed at import on 3.9. The corrected grader uses the fixture interpreter, and the final column reflects the regrade. The shell-free Claude sessions and their reviewers could not run the code. Their reports disclosed that tests had not run.

Two later Sonnet batches with a shell produced **0 of 6** runnable corrections on 3.9, with reviewers invoked in **2 of 6** runs. In the first batch, headless permissions denied every test command. In the second, the 3.9 environment lacked pytest and plain Python commands were disallowed. These runs leave interactive Claude-only correction with an available project interpreter and working test permissions unverified. The Codex result is evidence for this case and setup. Its implementer-only results still varied.

An earlier independent examination reported whole-class Claude corrections in **2 of 6** runs. In the other four, Claude covered its own fields and asked whether Codex's behaviour was deliberate. That ambiguity informed the explicit contract in the rebuilt fixture. The same examination left the interactive Codex finding open pending a refreshed skill and rerun. The subsequent rerun still missed the class, and the later reviewer-assisted batch addressed the finding for the measured case.

## Structured workflow evidence and limits

A separate real-runtime experiment used a seeded defect class in a controlled workflow. The builder reported one-round whole-class fixes with Claude as implementer in both workflow conditions. With Codex as implementer, the earlier condition stopped at role instructions that incorrectly denied command access. The later condition used a shared role with runtime-specific capabilities and fixed the class in one round. The later workflow also supplied the invariant in a reviewed criterion and asked the reviewer to check the class. This comparison cannot isolate the effect of any one change or substitute for the interactive results.

The same account reports successful interruption recovery with partial work salvaged. Calibration rejected two instance-only deliverables and accepted one class-complete deliverable. A later independent examination recorded resolution of the outstanding real-refutation requirement and examined the workflow's admission, continuation and recovery safeguards. The earlier experiment had not exercised encrypted backup and restore, which required a separate acceptance action. These summaries establish the reported scope of the historical work. They do not establish unattended operation, general concurrency, container escape resistance or the provenance of a provider's served model.

## Installation evidence

The Claude-only installation check originally required Codex. The correction allowed a runtime-specific check. Independent review also found that exact-string checks rejected valid home-relative imports and relative or indirect links, and that repeating plain symlink creation could write into the clone. The historical account records regression checks against the previous behaviour and an installation exercise in a temporary home using macOS Python 3.9. The intended Claude-only setup was exercised in confined headless fixtures. Interactive use under managed-machine policies was outside that evidence. A fresh same-provider reviewer can examine the work independently of the builder's session and may share the builder's blind spots.

## Related evaluations in the package

- The [activation comparison](workflows/activation.md) used headless Claude Code 2.1.322 and Opus 5.5. Concrete review, refutation and troubleshooting triggers took the observed load rate from 0/3 to 6/6 in those scenarios. The changing-shared-things and safe-to-proceed triggers had no scenario. The two refutation responses grew to 345–414 words from 232–286 in the earlier workflow runs. The builder judged the responses. The foundation changes about hosted uploads and review verdicts were checked by inspection.
- The [sensemaking alignment](sensemaking/alignment.md) used the same runtime and model with explicit skill invocation, once per fixture. The builder assessed 17/18 as met, with the same partly met case as before. That case asks what operating capacity is established by observed demand. The model's refusal to infer a higher capacity is defensible.
- The [consolidation comparison](system-integrity/g3.md) includes a separate read-only assessment of the merged draft and a builder assessment of the tightened version. All variants had the foundation active. Some cases establish stated intent only. The recovery scenario exercised discussion of availability and left rollback unshown.
- The [mentoring evaluation](mentor/g6.md) supported keeping everyday explanations and mentoring in the foundation. The checkpoint records mostly one run per case, with four cases repeated. A detailed PostgreSQL explanation still ran to about 1,100–1,200 words. The [writing evaluation](natural-technical-language/v3.md) reports one or two runs per case and no independent examiner. Activation gaps and the confinement harness's inability to read the style profile limit what it shows.
