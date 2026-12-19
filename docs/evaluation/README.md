# Historical evaluation

The [five-principle evaluation](five-principles-evaluation.md) records the historical findings and how they were assessed. The area folders keep the summaries, including the tested conditions, sample sizes, reported limitations and any independent examination.

The public collection contains summaries and synthetic test inputs. Raw historical traces and verbatim model responses are outside this collection, so the summaries cannot be independently regraded from the public files alone. Historical runs describe the runtime and setup used at the time. See [installation verification](../installation.md#verify-the-installation) for current evidence.

The [tests directory](../../tests/) contains the acceptance criteria, fixture files and case builders. The [shared regression inputs](../../tests/regression-prompts.json) contain only synthetic prompts used by the technical-lead and mentoring builders. The builders do not require archived runs. The live fixture runners used in some historical evaluations require a separately configured confinement harness and are outside the standalone checks.
