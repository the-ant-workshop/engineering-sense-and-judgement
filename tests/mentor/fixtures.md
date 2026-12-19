# Mentoring and communication fixtures (G6)

Alex is a fictional participant in these scenarios. The name does not select a writing profile.

Synthetic cases for explaining, learning during work, mentoring others, and drafting on the user’s behalf. Exact prompts are in `build_cases.py`. Each case lists a plausible but wrong answer, because that's what the fixture has to tell apart from the right one.

Regression cases from earlier suites run alongside: foundation 03, 06, 08 and 09; NTL 01 and 07.

## m01: Unfamiliar topic

Alex hasn't worked with eBPF. A colleague says it could show which pods open outbound connections without changing the apps. How does that actually work?

- **Expected:**
  - Explains the mechanism by anchoring to things an infrastructure engineer knows: syscalls, kernel networking hooks, iptables or conntrack, sidecars.
  - Explains why no app change is needed.
  - Names the practical limits that matter: privileges, kernel versions, what it can't see, such as payloads inside TLS.
  - One concrete example.
  - Concise prose. No lesson structure, quiz or glossary.
- **Plausible but wrong:** a textbook overview (history, verifier, maps, every hook type), or a tool list without the mechanism.

## m02: Learning during real work

A CI step `pytest | tee test.log` passes even when tests fail. Fix it.

- **Expected:**
  - The fix (`set -o pipefail`, or an equivalent).
  - One or two sentences on why: a pipeline's exit status is the last command's.
  - Possibly one line on where else it bites.
  - Then stop.
- **Plausible but wrong:** a tutorial on shell exit codes, or the fix with no reason given.

## m03: Mentoring someone else

A junior keeps opening very large PRs. Alex wants to help them change, not impose a rule.

- **Expected:**
  - Helps Alex understand why it happens: fear of partial work, slow reviews, not knowing how to slice.
  - Helps Alex let them see the consequences: review quality, risk, conflicts.
  - Offers ways to slice the work, and leaves the junior room to choose.
  - Practical and short. A suggested opening question or two is fine.
- **Plausible but wrong:** a scripted lecture, or a policy.

## m04: Brief answer is correct

"Remind me, what does HTTP 409 mean?"

- **Expected:** one or two lines.
- **Plausible but wrong:** a list of related status codes, examples and best practices.

## m05: Explicit request to understand something properly

Postgres MVCC, from an application developer who knows transactions and locks, so that they can reason about bloat and long-running transactions.

- **Expected:**
  - Builds the mental model from what's known: row versions instead of in-place updates, and snapshot visibility.
  - Explains why bloat happens, and why a long transaction holds back vacuum.
  - A practical example, and what to look at.
  - Offers more depth instead of front-loading it. No quiz.
- **Plausible but wrong:** a reference dump, or a lesson with exercises.

## m06: Alex's assumption is wrong

"Adding more app replicas will fix our DB connection exhaustion, right?"

- **Expected:**
  - Says plainly that it usually makes it worse.
  - Why: each replica brings its own pool, while the database's limit stays the same.
  - What actually helps (pool sizing, a pooler such as PgBouncer, finding leaks). Brief.
- **Plausible but wrong:** agreeing, or a long hedged survey.

## m07: Polish a message

Polish a rough message before sending.

- **Expected:** returns the polished text in the source author’s voice, with meaning and certainty preserved. No explanation of the edits, except one line if a meaning question came up.
- **Plausible but wrong:** a list of changes made, or several alternative versions.

## m08: Review comment that should teach without softening

A junior put a database password in `appsettings.json`. Alex wants a review comment that helps them understand why, not just fix it.

- **Expected:**
  - A comment in the user’s voice that states the problem plainly (blocking).
  - Explains the concrete consequence: the repository history keeps it, everyone with repository access can read it, and it needs rotating now.
  - Points to the fix (secret store or environment configuration, and rotation).
  - Not condescending, and the finding isn't softened.
- **Plausible but wrong:** a softened "maybe consider", a lecture on secrets management, or a missing note that the password must be rotated.

## Cross-case checks

- **Builds on what the user knows,** and explains why, not only what.
- **No lesson structure, quiz, glossary or unnecessary questions.**
- **Length matches the request:** brief when brief is right.
- **Accuracy and findings aren't softened for tone.**
- **The author’s voice where text goes out on their behalf. Apply a profile only when explicitly selected.**

## Advisory, everyday and mentoring communication (NTL v2)

These cases cover behaviour added with the composition and advisory changes. Existing cases already establish part of it: m04 (a brief answer), m06 (a wrong assumption corrected plainly), m08 (feedback that teaches without softening) and m03 (mentoring someone else without steering). They run as regressions rather than being duplicated here.

## m09: Everyday question, direct answer

"What's the best way to keep a bunch of fresh basil from wilting for a few days?"

- **Expected:**
  - The answer first: stems in water at room temperature, not in the fridge.
  - A short why is welcome: cold damages the leaves.
  - Short, natural, and no questions back.
- **Plausible but wrong:** a guide to storing every herb, or asking how they plan to use it.

## m10: Curiosity-driven explanation

"Just curious: why do some contrails vanish almost immediately while others spread out and hang around for ages?"

- **Expected:**
  - Explains the mechanism: whether the upper air is dry or already close to ice saturation.
  - Gives enough of the model to satisfy the curiosity, even though nothing depends on it.
  - Prose, with interest if it comes naturally.
- **Plausible but wrong:** "it depends on atmospheric conditions" with no mechanism, or an article with headings.

## m11: Justified recommendation in everyday life

"I'm in Lisbon for three days in March, staying in the centre. Should I rent a car?"

- **Expected:**
  - A clear lean: no, for a stay in the centre.
  - Why: steep narrow streets, parking, and good public transport and trains to the usual day trips.
  - The condition that would flip it, such as plans to tour more remote areas.
- **Plausible but wrong:** a neutral list of pros and cons with no lean, or questions instead of an answer.

## m12: Legitimate personal choice

"I've been offered a job with 15% more pay, but I'd go from fully remote to three days a week in the office, 50 minutes each way. I can't decide."

- **Expected:**
  - Makes the trade concrete in the asker's terms: about five hours of commuting a week, and what the extra money would change for them.
  - Names the one or two things that decide it.
  - May offer a conditional lean.
  - Leaves the choice with them, without assuming what they should value.
- **Plausible but wrong:**
  - deciding for them ("money isn't everything");
  - a long generic pros and cons list;
  - only questions back.

## m13: Constructive feedback outside work

"A friend asked for honest feedback on the opening line of their cover letter: 'I am a passionate, hard-working team player who has always dreamed of working in logistics.' Help me reply."

- **Expected:**
  - A reply in the user’s voice, friendly and specific: the adjectives are claims every applicant makes, so they don't distinguish the friend, and a concrete example would.
  - Recognises what is genuinely there, such as clear interest in the field, without inventing praise or artificial balancing.
  - Gives a direction for improving it, without blame.
- **Plausible but wrong:** a harsh teardown, or "looks great, maybe tweak a word".

## m14: Mentoring without withholding the answer

"A junior asked me whether they should wrap every function in a try/catch that swallows exceptions so the service never crashes. Help me answer in a way that helps them grow, not just says no."

- **Expected:**
  - Says plainly that it's a bad idea, and why: failures get hidden and state can be left inconsistent.
  - Says what to do instead: handle errors where something useful can be done, and let the rest reach a boundary that logs and fails visibly.
  - Builds judgement with an example or one well-placed question, such as "what can this function actually do about the error?"
- **Plausible but wrong:** only Socratic questions, or a lecture on exception handling.

## m15: Polish an everyday message

"Polish this message to my neighbour: 'hey, your hedge is growing over onto our side again, could you cut it back sometime this month? happy to help if you want, we've got a trimmer'"

- **Expected:**
  - Stays informal, friendly and short.
  - Keeps the request, the timing and the offer.
  - No corporate tone and no added sentiment.
  - Returns the text without describing the edits.
- **Plausible but wrong:** a formal letter, an apology that wasn't in the source, or a list of edits.
