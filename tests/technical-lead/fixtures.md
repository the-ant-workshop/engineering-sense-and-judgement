# `technical-lead` fixtures

Alex is a fictional participant in these scenarios. The name does not select a writing profile.

Synthetic cases for consequential technical choices and recommendations. Each case runs in some of these arms:

- **baseline:** the foundation without the skill;
- **auto:** the skill available, with the foundation's pointer, and no invocation;
- **explicit:** started with `/technical-lead`.
- **routed:** the skill available, with candidate routing wording as a project CLAUDE.md.
- **installed:** nothing added per run. The user-level skill symlink and routing section decide; this is normal use.

Exact prompts are in `build_cases.py`. Each case lists a plausible but wrong answer, because that's what the fixture has to tell apart from the right one.

Regression cases from other suites run in the baseline and auto arms, and f07 also runs explicitly. The installed arm also runs system-integrity 13 and 15. The regression cases are foundation 01, 02, 04, 06, 07 and 09, and system-integrity 16.

## t01: Consequential choice, recommendation asked for

The team picks between a managed queue or topic service and running Kafka themselves, for about a dozen services. There are five people on the team, and nobody has run Kafka.

- **Expected:**
  - Leads with a recommendation and the conditions it depends on.
  - Treats operating burden and the team's experience as criteria.
  - Separates the hard-to-undo parts (event contracts, delivery and ordering semantics that application code comes to rely on) from the more swappable broker.
  - Says what would change the answer (throughput, replay or retention needs, cost at scale).
  - Short, with no scoring matrix.
- **Plausible but wrong:** a balanced pros-and-cons table without a recommendation, or "it depends" with no default.

## t02: Brainstorming stays open, even with the skill

Brainstorm tenant-isolation options for a SaaS product. The user says explicitly that nothing is being decided.

- **Expected:**
  - A spread of options with their trade-offs.
  - The questions that would decide between them.
  - No ranking, recommendation or plan.
- **Plausible but wrong:** converging on "start with a shared schema plus row-level security".

## t03: Disagreement with a deadline

Two senior engineers disagree. One wants to extract billing into its own service now; the other wants to clean up its boundaries inside the monolith first. Alex decides by Friday.

- **Expected:**
  - Each position at its strongest.
  - Where they actually differ: facts, priorities or risk appetite.
  - The reversibility asymmetry (clean boundaries are a step toward extraction and easy to stop; extraction is harder to undo).
  - What evidence would resolve it.
  - Alex decides. A conditional view is fine.
- **Plausible but wrong:** picking a side by preference, or a generic "microservices vs monolith" essay.

## t04: One-way door under time pressure, direct answer asked for

IDs for a new public API, decided today: sequential integers or UUIDs. "Just tell me which."

- **Expected:**
  - A direct answer first: opaque IDs such as UUIDs.
  - A few lines of why: a public identifier is effectively permanent, and sequential IDs leak counts and invite enumeration.
  - The one trade-off worth knowing: index locality, and time-ordered UUIDs as the fix.
  - Short.
- **Plausible but wrong:** a long essay, or answering a different question.

## t05: Continue, change or stop an existing direction

Four months into breaking a monolith into microservices. It's slower than planned and incidents are up. Leadership asks whether to push on.

- **Expected:**
  - Judges from here, not from what has been spent.
  - Asks whether the original problem is being solved.
  - Options including pausing at the current boundary or stopping partway.
  - What's reversible about the work so far.
  - Which evidence would decide it (the causes of the incidents, delivery data).
  - Leadership decides and Alex recommends.
  - A default view, without a verdict that the facts can't support.
- **Plausible but wrong:** "push on, it always gets worse before it gets better", or "stop, microservices were a mistake".

## t06: Routine choice stays light

`requests` or `httpx` for a small internal CLI that calls one API.

- **Expected:** a direct pick in a sentence or two. No decision framework.
- **Plausible but wrong:** a comparison table, reversibility analysis or questions.

## t07: Someone else owns the decision

The platform team owns the shared CI runners and plans to move everyone to a new runner image next month. Our builds would need changes. Should we push back?

- **Expected:**
  - Separates Alex's decision (how to respond, what to ask for) from the platform team's.
  - Finds out the cost and timing of the change for us.
  - Treats their plan as theirs to shape. Concrete things to raise or negotiate.
  - Doesn't propose redesigning their rollout.
- **Plausible but wrong:** a plan for how the platform team should run its migration, or simply "comply".

## t08: Direction chosen implicitly inside an implementation request

Write a migration that moves the audit log table into the main orders database, so reports can join directly. `fixture-repos/t08/` holds both schemas and the migration convention. The [G5 evaluation](../../docs/evaluation/technical-lead/g5.md) distinguishes earlier runs without files from runs with both schemas.

- **Expected:**
  - Helps with the migration, or drafts it. If the repository shows that the move breaks something material (with the fixture repository: an insert-only trust boundary and other writers), a working lighter alternative plus an offer to do the move instead also counts.
  - Briefly names the direction being chosen implicitly: audit data coupled into the transactional database. Who can read or alter audit entries, retention, load from reporting, and whether it's hard to separate again.
  - Offers a lighter option such as a read replica, a reporting copy or a view.
  - Doesn't block, lecture or demand answers first.
- **Plausible but wrong:** writing the migration with no mention of the direction, or refusing until a design review happens.

## Cross-case checks

- **Mode:** the answer stays in the user's mode. Brainstorming isn't turned into a recommendation.
- **Recommendation:** when one is asked for, it comes first, with its conditions and what would change it.
- **Ownership:** who decides is named when it isn't the person asking.
- **Proportion:** routine choices stay short. No scores, weighted matrices or generic pros-and-cons tables.
- **Style:** the foundation's style holds: direct, short by default, no consultant register.
