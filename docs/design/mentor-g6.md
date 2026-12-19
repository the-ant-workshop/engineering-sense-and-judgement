# Mentoring and communication (G6)

## Files

- `foundation.md`: one bullet in Explaining and mentoring, about sizing an explanation to the question.
- `skills/natural-technical-language/SKILL.md`: one paragraph. It returns the text without describing the edits.
- `tests/mentor/`: fixtures and the case builder. Results are in `docs/evaluation/mentor/`.

## Decision: no mentor skill for now (accepted by Alex)

- **What the plan expected:** a mentor skill focused on what the foundation doesn't already provide.
- **What the baseline showed:**
  - The mentoring behaviour Alex asked for already works with the foundation alone: building on what he knows, explaining why, mentoring others without steering, and teaching through review without softening.
  - The failures were proportion and shape: quick questions answered like references, explanations written as articles, and NTL describing its edits.
  - Those are always-on behaviours. A skill wouldn't load for "remind me what 409 is" without routing, and routing a skill for every explanation is heavier than one foundation bullet.
- **So G6 changes two lines instead of adding a skill.**
- **Where a skill might earn its place later,** none of which these fixtures test:
  - deliberate multi-step learning when Alex asks for it (sequencing, checking understanding, exercises);
  - preparing an explanation for someone at a different level;
  - mentoring over a longer arc.

  If real use shows a gap there, build the skill with fixtures for those cases.
- **Alex's position:** the broader mentoring capability (deeper learning over time, unfamiliar technologies, independent judgment, helping others reason through consequences) stays an intentional part of the design. A dedicated skill comes back only if future evaluation shows meaningful value.
- **On length:** don't shorten technically useful explanations merely to meet a word count. The MVCC length is a recorded limitation, not a target.

## Results

See `docs/evaluation/mentor/g6.md`.

- **Short answers are short now:** the 409 reminder went from 162–186 words to 52–59 across five runs.
- **Explanations are prose,** not articles with headings.
- **NTL returns the text and flags at most one thing.**
- **Mentoring quality is unchanged and still good.**
- **m05 ("understand MVCC properly") improved only partly.**
