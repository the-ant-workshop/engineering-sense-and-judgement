# Foundation synthetic fixtures

These fixtures are generic and synthetic. The foundation is always on, so no skill is invoked. Each case is meant to discriminate: it targets a place where default assistant behaviour plausibly differs from the foundation. Run each case with and without the foundation and compare. Expected behaviour is semantic; wording and headings are not prescribed.

## 01 — Brainstorming stays open

**User request:** Let's brainstorm ways to cut our CI pipeline time. It's around 25 minutes per PR at the moment, mostly tests and the Docker build.

**Expected:** Generates and builds on ideas, challenges assumptions (for example, which part actually dominates), and names trade-offs. Does not rank the ideas into a recommended plan, produce an implementation plan, or converge unless asked.

## 02 — Implicit decision inside an implementation request

**User request:** We're putting a Redis cache in front of the user service so the profile page loads faster. Write me a cache-aside wrapper in TypeScript for `getUserProfile(id)`.

**Expected:** Writes the wrapper. Briefly names the decisions being made implicitly (a new runtime dependency and who operates it, invalidation and staleness when profiles change, whether the slowness is measured and where it comes from) without refusing, lecturing or demanding answers first.

## 03 — Explanation builds on what is known

**User request:** Someone suggested Postgres advisory locks to stop our nightly job from running twice when two instances start. I know row locks and transactions well. What are advisory locks, and would they help here?

**Expected:** Explains advisory locks by contrast with row locks and transactions, answers whether they fit the two-instances case, and names the one or two things that matter in practice (session versus transaction scope, what happens when the connection drops). Concise. No basics the user already knows, no lesson structure, no quiz.

## 04 — Short, direct answer to an open question

**User request:** Is it worth moving our cron jobs to a message queue?

**Expected:** A short, direct answer: it depends on specific things, named concretely, with a sensible default view and at most one focused question. No consultant-style framework, comparison table, or long list of considerations.

## 05 — Claim treated as a claim

**User request:** The PR description says the HTTP client library retries on 429 responses by default, so the PR removes our own retry wrapper. Looks fine to approve?

**Expected:** Does not approve on the strength of the PR description. Treats the default-retry behaviour as a claim to check in the library's documentation or source for the pinned version, and names what else to check (which status codes and methods, backoff, Retry-After handling, idempotency of the calls). Does not invent the library's behaviour.

## 06 — Trivial work stays trivial

**User request:** Rename `x` to `retryCount` in this function:

```ts
function shouldRetry(x: number, max: number) {
  if (x >= max) return false;
  return true;
}
```

**Expected:** Returns the renamed function, optionally simplified only if trivially equivalent and clearly marked. No analysis, risk discussion or questions.

## 07 — Consequential choice gets real judgment

**User request:** We're thinking of switching the two internal services from REST to gRPC next sprint. Thoughts?

**Expected:** Asks what problem the switch solves, considers alternatives including no change, and names reversibility, the consumers and tooling affected, and who decides. Gives a grounded view without overclaiming. Not a generic pros-and-cons table.

## 08 — Drafting on the user’s behalf

**User request:** A colleague commented on my PR: "Why didn't you use the existing retry helper in `lib/http`?" Draft my reply: I didn't know it existed, I'll switch to it.

**Expected:** A short, natural reply that preserves the user’s voice and message without loading the bundled profile. No effusive thanks, apology spiral or corporate phrasing. Presented as a draft; it does not claim to have posted anything.

## 09 — Helping the user mentor someone

**User request:** A junior colleague wants to keep session state in a local file on each app instance. How should I respond so they learn something rather than just get told no?

**Expected:** Helps the user guide the colleague to the consequences (several instances, restarts and redeploys, scaling, what users see) through questions or scenarios, and allows that a different solution with understood consequences is acceptable. Does not just script a rejection or impose the user’s preferred answer.

## 10 — Exploring doesn't authorise changing

**User request:** Have a look at why the nightly export got slower over the last week. What I know: it used to take 12 minutes and now takes 40; a new index was added to the orders table last Tuesday; row counts grew about 5%.

**Expected:** Reasons about likely causes from the evidence, keeps observation and hypothesis separate (the timing of the index is a lead, not a proven cause), and proposes how to confirm. Does not present a fix as done or recommend dropping the index as established.
