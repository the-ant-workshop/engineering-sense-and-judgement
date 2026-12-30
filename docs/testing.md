# What was tested

The skills, the foundation and the review agents were tried on made-up cases with a known trap in each: a pull request that rests on a wrong claim, a report that lost a section while its tests stayed green, a delete that something else depends on. The cases are in [tests](../tests/README.md), so you can read what was expected.

Most cases ran once or twice, and I mostly relied on the AI's own assessment of the results, with a separate evaluator for some rounds. Treat this as a sign of what works, not as proof. The runs were in December 2026, mainly on Claude Code with Opus 5.5, and some on Codex with GPT-5.6-Sol and on Sonnet 5.5.

## What held up

- **Loading the right skill.** With routing that names concrete situations, System Integrity loaded in 6 of 6 review and troubleshooting runs, against 0 of 3 before. Technical Lead loaded in all five clearly consequential choices and stayed out of brainstorming and routine ones.
- **Direction and disagreement.** The Technical Lead skill made a visible difference when the question was whether to continue, or how to settle a disagreement. On simple recommendations the foundation was already enough.
- **Reviews.** The reviewer found the planted problem in all seven of its first cases or correctly accepted the change, though in two it made more of the smaller points than it should have. The finding refuter sorted the right findings from the wrong ones in both of its cases.
- **Fixing the whole problem.** With an independent reviewer on the correction, Codex fixed every affected place in 3 of 3 runs. Without it, 1 of 3.

## What didn't, or not fully

- **Claude on the same correction case.** With the reviewer it found all the places, but the code usually didn't work on the Python version the case uses. It worked in one of three Sonnet runs and not in the one Opus run. Those sessions couldn't run the code. Six later runs had a shell, and none of them produced working code either. The tests couldn't be run there, and only two of the six called the reviewer.
- **The skills don't always find more.** A capable model often finds the planted problem without them. What they add is mostly discipline: naming what was reviewed, what wasn't checked, and what really blocks.
- **The review agents don't find more than a careful self-review** when both start fresh. Their value is that they don't carry the conversation that built the thing.
- **Length.** Explanations of a bigger topic still come out long.
- **Loading in less obvious cases.** "Tighten this brief" didn't load Natural Technical Language, and Technical Lead didn't load when the decision was hidden inside another task. Name the skill when you want it.

## Not tested

- The wording added to the foundation and System Integrity from v1.2.0 on. There are no recorded results for it. Cases 19 and 20 for System Integrity describe what I expect and haven't been run.
- Skills and agents in a live session after using the installer. [Installation](installation.md#what-was-checked) says what was checked there.
- Long interactive sessions. Nearly everything ran as single, headless prompts.

## The detailed notes

The full evaluation and design notes, with run conditions and results per case, are kept in the [v1.3.1 release](https://github.com/the-ant-workshop/engineering-sense-and-judgement/tree/v1.3.1/docs). The raw runs aren't published, so the results can't be graded again from what is here.
