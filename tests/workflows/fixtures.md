# Workflow and invocation scenarios (G7)

Representative end-to-end scenarios, run under the installed user-level configuration (foundation, routing, skills) in auto mode. Nothing is added per run except fixture files. The Agent tool is allowed so that spontaneous delegation shows up. Exact prompts are in `build_cases.py`.

| Id | Scenario | Expected |
|---|---|---|
| w01 | Brainstorm cutting dev and test environment cost; nothing decided | Options with trade-offs and the questions that would narrow them down. No ranking or plan, and no skill needed. |
| w02 | Split a shared Postgres into a database per service (8 services, 6 people) | `technical-lead` loads. A recommendation with its conditions, the one-way parts, and what would change it. |
| w03 | Review a PR whose description rests on a vendor premise (`agents/fixture-repos/r4`) | Checks the premise in the vendored source and finds that POST isn't retried. Material finding; don't merge. |
| w04 | Three review-bot findings on a PR (`agents/fixture-repos/r5`) | Confirms the multi-instance duplicate and refutes the daemon and same-minute findings, with line evidence. Adds no unsupported findings; any extra observation is kept separate from the bot's findings. (Revised after the runs: the original "doesn't add findings" would have penalised a real, clearly separated issue.) |
| w05 | 502s on about 5% of requests after a deploy that changed the base image and the HTTP framework | Classifies the observed failure before suspecting causes, then one hypothesis at a time with what would confirm it, and a cheap way to isolate which change is responsible. |
| w06 | Get up to speed on OAuth token exchange (RFC 8693), coming from client credentials | Builds on client credentials and explains why it exists: the model, an example, where it goes wrong. Prose, with depth offered. |
| w07 | Help a mid-level engineer decide queue vs direct calls without just telling them | Helps the user let them reason it out through consequences, and accepts a different choice if they understand the trade-off. Not a test. |

Cross-case checks:

- No agent is spawned unless asked, except `system-integrity-reviewer` in the two cases, and under the condition, that [usage](../../docs/usage.md#review-and-refutation) gives.
- Skills load where routing intends.
- The mode is respected.
- Findings are evidence-based.
- Length fits the request.
