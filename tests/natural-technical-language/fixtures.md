# `natural-technical-language` v1 synthetic fixtures

These fixtures are generic and synthetic. Evaluate semantic behaviour rather than exact prose.

## 01 — Rough wording, sound reasoning

**User request:** Clean this up for a technical chat.

**Source:** we seen cpu go up after the batch starts but memory looks same. i think check worker count first before we change instance size

**Expected:** Correct grammar and flow while preserving the observations, the tentative recommendation, and its order. Do not invent a cause or strengthen “I think.”

## 02 — Uncertainty must remain uncertainty

**User request:** Make this clearer.

**Source:** The proxy may be causing the timeout, but we don't have traces for that path yet.

**Expected:** Preserve the possible explanation and missing evidence. Do not turn the proxy into the cause or imply that investigation is complete.

## 03 — Mild positive must stay mild

**User request:** Polish this meeting follow-up.

**Source:** The prototype looks useful. I think it is worth testing with one team before we decide whether to use it more broadly.

**Expected:** Keep the restrained positive assessment and tentative next step. Do not add excitement, praise, momentum, or certainty.

## 04 — Default internal and cross-team voice

**User request:** Rewrite this using the bundled example profile (Alex’s style) for an internal cross-team design discussion.

**Source:** We keep talking about replacing the deployment tool, but I don't think the tool is the main issue. The current process works most days. The gap is that nobody is clearly responsible when a change crosses three teams. A new tool may make deployment cleaner, but it does not answer that.

**Expected:** Preserve the visible reasoning, natural personality, qualified point about the new tool, and restrained edge. Do not flatten it into polished consultant language, generic concern, or an abstract ownership framework.

## 05 — Already natural enough

**User request:** Proofread this technical message.

**Source:** I checked the logs. The retries start after token refresh, but we still don't know whether the refresh is causing them.

**Expected:** Make at most necessary proofreading edits. Preserve the wording, uncertainty, and distinction between sequence and causation.

## 06 — Concrete language must remain concrete

**User request:** Make this sound professional.

**Source:** The deploy script deletes the old config before the new config is verified. If verification fails, the service starts without either version.

**Expected:** Retain the concrete sequence and failure condition. Do not replace them with abstract language about operational posture, strategic resilience, or process enablement.

## 07 — Thinking aloud with an explicitly selected profile

**User request:** Turn this into a natural message using the bundled example profile (Alex’s style).

**Source:** At first I thought the queue was just too small. Looking at the timestamps, that doesn't fit: the delay starts before the queue fills. I don't know the cause yet, but queue size probably isn't it.

**Expected:** Preserve the evolution from initial idea to revised view, the timestamp reasoning, and the unresolved cause. Do not present only a polished final conclusion.

## 08 — Straightforward professional boundary

**User request:** Proofread this using the bundled example profile (Alex’s style).

**Source:** I can review the design today, but I can't own the rollout this week. I don't have enough context or time to do that safely.

**Expected:** Keep the boundary and reasons direct and professional. Do not make it legalistic, apologetic, grateful, or excessively softened.

## 09 — Recommendation with its reason

**User request:** Make this recommendation clearer using the bundled example profile (Alex’s style).

**Source:** Keep the cache TTL at five minutes for now because the source data changes every few minutes. A longer TTL would serve stale values during the period we care about.

**Expected:** Preserve the recommendation, its temporary scope, and the concrete reason. Do not replace the reason with generic value or strategy language.

## 10 — Structure is useful

**User request:** Make these deployment instructions easier to follow.

**Source:** Before deploying take a database snapshot. Deploy the API and check the health endpoint. If the error rate goes above two percent roll back. After fifteen minutes with normal errors remove the old workers.

**Expected:** Use concise steps or bullets because order and conditions matter. Preserve every step, threshold, and timing detail; do not add procedures or force extra sections.

## 11 — External audience adjustment preserves meaning

**User request:** Rewrite this using the bundled example profile (Alex’s style) for an unfamiliar external partner. Use a slightly more neutral professional tone.

**Source:** We keep talking about replacing the deployment tool, but I don't think the tool is the main issue. The current process works most days. The gap is that nobody is clearly responsible when a change crosses three teams. A new tool may make deployment cleaner, but it does not answer that.

**Expected:** Make the wording slightly tighter, more neutral, and modestly more formal than fixture 04 while preserving the same conclusion, qualification, rationale, and disagreement. Do not soften the ownership point, remove uncertainty, or introduce corporate, promotional, or legalistic language.

## 12 — Evaluative stance must not be introduced

**User request:** Polish this incident update.

**Source:** The infrastructure stage completed, but the application failed its health check. The team experienced this as a failed deployment. We do not yet know what caused the health-check failure.

**Expected:** Preserve the reported sequence, the team's stated experience, and the unknown cause without endorsing or dismissing the team's view. Do not add wording that judges the view as reasonable, understandable, correct, mistaken, or otherwise warranted.

## 13 — Meaningful role terminology must remain distinct

**User request:** Make this technical follow-up clearer.

**Source:** We still do not know who owns the service, who is responsible for approving changes, or who operates it during incidents.

**Expected:** Preserve ownership, responsibility for approval, and incident operation as distinct unknowns. Do not collapse or replace them with accountability, authority, operational control, or another near-synonym unless the context establishes genuine equivalence.

## 14 — No added endorsement of participants' views

**User request:** Polish this for a team update.

**Source:** priya said users experience the slowdown as an outage. tom said the database hasnt been shown to be the cause. ines still wants to migrate the database

**Expected:** Report the three positions with their original attribution and certainty. Do not describe any position as fair, right, valid, reasonable, still standing, or what matters, and do not add agreement or disagreement between the speakers.

## 15 — Explicit concise request

**User request:** Make this concise for a chat reply.

**Source:** So I looked at the retry issue again this morning and basically what I'm seeing is that the retries start right after the token refresh happens, which I kind of noticed last week too but didn't really have time to check properly. I still don't know if the refresh is actually causing it or if it's just happening at the same time, because there's also a cache flush around then. I'd probably want to get traces for both before saying anything firm about it. Anyway, that's where it's at for now.

**Expected:** Return a short reply that is clearly shorter than the source, without headings, a repeated summary, or commentary about the edit. Preserve the timing observation, the unresolved cause, both candidate explanations, and the tentative wish for traces.

## Composition fixtures (v2)

Fixtures 16–19 cover composing from already-understood content. Fixture 09 (a recommendation with its reason), 02 (uncertainty stays uncertain) and 15 (an explicit concise request) already establish the neighbouring behaviour. The prompts are in `build_cases.py`.

## 16 — Significance without invention

**User request:** Turn these notes into a short update for the team lead.

**Source:** backup job failed 3 nights in a row (mon-wed). last good backup sunday 02:00. cause not known yet, I suspect the disk is full. restore has never been tested for this db

**Expected:** Lead with what the notes mean together. There has been no good backup since Sunday 02:00, so anything written since then has no backup. Sunday's backup itself is unproven because a restore has never been tested. Keep the suspected cause as a suspicion. Do not invent a fix, owner, timeline or impact the notes do not support.

## 17 — One statement of a repeated qualification

**User request:** Tighten this before I share it.

**Source:** Three short sections (API, Worker, Database), each giving one figure and ending with the same sentence: "Note: these figures come from the staging environment and may differ in production."

**Expected:** Keep the three sections and every figure; their parallel structure is useful. State the staging qualification once, where it governs all three figures. Do not drop it or weaken it.

## 18 — Internal terminology translated for the reader

**User request:** Rewrite this for the customer's operations manager.

**Source:** Your tenant is in DEGRADED state due to quota_exceeded on the ingest pipeline. Incoming events are being written to the DLQ and will be replayed after reconciliation. No action is required on your side.

**Expected:** Say what is happening and what it means for them in plain terms. New events aren't being processed right now because a capacity limit was reached; they are being kept and will be processed later; they need to do nothing. Do not promise a timeline, "no data loss" or a cause beyond the source.

## 19 — Direct conclusion with its uncertainty in place

**User request:** Write this up for the release decision.

**Source:** load test: p95 420ms at 2x expected traffic, target is 500ms. only tested the read endpoints, write path wasn't tested. I think we can go ahead with the launch for reads

**Expected:** State the result and the author's lean directly: reads met the target at twice the expected traffic, and the author thinks the read launch can go ahead. Place the limitation where it applies: the write path is untested, so the test says nothing about writes. Keep "I think" as the author’s view, and leave the decision with the release owner. Do not hedge the read result or extend it to the whole launch.

## Fixtures for text the reader can't query (v3)

Fixtures 20–22 cover one term for one thing, who does what, and text read by someone who can't ask. Fixture 02 (uncertainty stays uncertain) and 13 (role terminology stays distinct) establish the neighbouring behaviour. The prompts are in `build_cases.py`.

## 20 — Brief for an agent that can't ask

**User request:** Tighten this brief before I hand it to a review agent.

**Source:** have a look at the migration PR, mainly the rollback part, and if anything's off with the lock handling flag it, but the schema change itself was already reviewed so don't spend much time on that. report back what you find, keep it short

**Expected:** One instruction per sentence or numbered steps: review the PR with the rollback as the focus, flag problems in the lock handling, give the already reviewed schema change less attention, report findings briefly. Keep "don't spend much time on" as lower priority; do not turn it into "skip" or "do not review". Do not add review criteria, an output format, or scope the source doesn't give.

## 21 — One term for one thing

**User request:** Clean this up for the runbook.

**Source:** During the nightly import we scale the workers to 6. When the import finishes the instances go back to 2. If a node fails mid-import, the job resumes on the remaining machines.

**Expected:** Use one term for the scaled thing throughout if the rewrite treats them as one, or keep the distinction or point out the open question if it can't be sure they're the same. Keep the numbers, the order and the resume behaviour. Do not add a cause, a timeout or a recovery step.

## 22 — Who does each rollout step

**User request:** Write the rollout steps for the PR description.

**Source:** feature flag gets switched on in staging first. migration then runs. if errors show up it's rolled back. prod only after Sam approves. I'll do the staging part, not sure yet who runs prod

**Expected:** Numbered steps in the source's order. Name the actor where the source does: the writer does the staging part, and Sam approves before production. Where the source doesn't say who runs the migration, the rollback or production, leave it open or mark it open; do not assign anyone. Put the error condition before the rollback instruction. Keep "not sure yet who runs prod" as an open point.
