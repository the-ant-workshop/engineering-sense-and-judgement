# `natural-technical-language` v2: composition and advisory communication

This note describes historical routing. The current [Natural Technical Language skill](../../skills/natural-technical-language/SKILL.md) applies a style profile only when explicitly selected.

## What changed

- **`skills/natural-technical-language/SKILL.md`:**
  - **Scope:** the skill composes, rewrites and polishes already-understood content. It owns how understanding is communicated, while facts, conclusions, uncertainty, judgement and recommendations stay with the source and the reasoning skills. Synthesis that connects what the source establishes is composition; adding what it doesn't establish is invention.
  - **Compose for the reader:**
    - start from the reader;
    - say what it means;
    - let each part add something;
    - keep uncertainty with what it qualifies;
    - translate internal names;
    - keep recognised strengths and choices;
    - state clear conclusions plainly and leave the decision with its owner.
  - **Answering, explaining, mentoring and advising:** how each reads. The foundation covers which one fits.
  - **Smaller changes:** everyday register in "Edit proportionately"; return one version and no alternatives unless asked; a pointer to the composition-checks reference for substantial writing.
- **`references/composition-checks.md`:** a new, optional review aid for longer writing. It isn't a checklist for every response.
- **`references/alex-style.md`:** the same voice carries into everyday and personal messages. Warmth, humour, curiosity and enthusiasm belong where they're real.
- **`foundation.md`:** the section is now "Explaining, advising and mentoring".
  - **The kinds of help:** answers, explanation, teaching, mentoring and advice are complementary, not a ladder, and reasoning is given when it helps understanding, supports a decision or satisfies curiosity.
  - **Don't withhold:** no holding back a justified answer or recommendation; mentoring isn't coaching by default.
  - **Legitimate choices:** shown in the person's own terms, with a lean but without imposing values. Something demonstrably wrong or unsafe is said plainly.
  - **Feedback:** genuine strengths, meaningful gaps, no blame or artificial balance.
  - **Writing as Alex:** now includes everyday and personal messages, because m15 showed NTL otherwise didn't load for them.
  - **Intro:** mentions everyday questions.
- **Fixtures:**
  - mentor m09–m15: everyday questions, curiosity, an everyday recommendation, a personal choice, feedback outside work, mentoring without withholding, an everyday message;
  - NTL 16–19: significance without invention, a repeated qualification, internal terminology, a direct conclusion with its uncertainty in place;
  - an NTL case builder, evaluation criteria for 16–19, and results in `docs/evaluation/mentor/ntl-v2.md`.

## Responsibilities after the change

- **The foundation** chooses the kind of help and its size, and holds the stance on feedback and choices.
- **NTL** shapes how the chosen help reads in text and composes documents.
- **`technical-lead`:** whether and what to recommend on a consequential choice.
- **`sensemaking`:** what the evidence supports.
- **`system-integrity`:** what the work touches.
- **`finding-refuter`:** unaffected.

No mentoring or advisory skill was created; mentoring stays in the foundation (G6).

## Deliberately not adopted

Reading-age targets, length-cut quotas, sentence-rhythm or punctuation metrics, mandatory templates and report formats, severity or persona scoring, motivational or mission-restating endings, an American English default, and any script, command-line or file-writing step.

## Research provenance

The [writing acknowledgements](../references/README.md#writing-and-composition) credit the guides explored for this revision. V2 adopted plain-language techniques for structuring an explanation around what the reader already knows and what they need to do. It puts the point where the reader needs it, keeps a necessary technical term and explains it in context, and translates internal labels into consequences when the evidence supports them. The optional [composition checks](../../skills/natural-technical-language/references/composition-checks.md) apply those ideas during editing, for example by catching repeated qualifications or a conclusion buried at the end.

Those choices work with the collection's engineering requirements. In a decision brief, putting the recommendation up front helps the reader see what is being proposed. Keeping its conditions beside it preserves what the evidence supports and leaves the decision with its owner. The same attention to meaning matters in a handoff, where a simpler term should still identify the right component or responsibility.

The advisory, everyday and mentoring guidance came from the collection's own requirements. The fixtures exercised those requirements alongside the writing choices above. The later [v3 writing changes](../references/README.md#asd-ste100-writing-techniques) added selected controlled-language techniques for instructions a reader may have to follow without clarification.

## Validation

- **Frontmatter:** the description is 468 characters, with supported keys.
- **References:** every file the skill points to exists.
- **Behaviour:** see `docs/evaluation/mentor/ntl-v2.md`.
- **Closure adjustments:** the description says the skill serves text written for the user as well as for others, and "Talking with Alex" notes that it can help compose a substantial explanation, comparison or piece of advice. The one-version rule now covers only unsolicited alternative drafts; exploring approaches stays open when that is the question.
- **Codex:** `~/.codex/skills` symlinks the skill folder, so the skill and its references stay current. `~/.codex/AGENTS.md` holds a copy of `foundation.md` followed by a Codex routing section, so the foundation part is refreshed by hand after each foundation change.
- **Activation:** the broader description covers everyday and composed text. The foundation's Writing as Alex bullet is what loaded NTL for the everyday message (m15). Ordinary conversational replies stay with the foundation; NTL didn't load for m09–m13.
