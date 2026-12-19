# `system-integrity` v2: consolidation with `system-impact`

## What changed

- `skills/system-integrity/SKILL.md` now covers both former skills. `skills/system-impact/` is removed.
- **The scope now covers discussion, exploration, decisions and troubleshooting**, as well as design, implementation and review. The former `system-impact` exclusion of "analysis-only requests" is gone. A short section says how to apply the reasoning when nothing is being changed, without producing plans or verification steps nobody asked for.
- **New content:**
  - naming the source of truth before and after the work;
  - undocumented behaviour that something relies on, now explicitly part of existing behaviour and of materiality;
  - a diagnosis section, kept separate from change-impact reasoning.
- **Rules owned by the foundation are referenced, not repeated:** evidence versus assumption, never presenting an unexecuted check as passed, modes and authority.
- **Machine integration on the work machine:** `~/.claude/skills/system-impact` was replaced by `~/.claude/skills/system-integrity`, and the user-level CLAUDE.md routing now points to `system-integrity`, with the scope above. The suggested wording is in `docs/design/runtime-integration.md`.

## Name

`system-integrity` was kept because it describes the combined responsibility: whether work is sound and fit for purpose within the system it lives in. The reviewer agents, README and the other machine's setup already use it.

## Where each rule went

| Source | Rule | v2 section |
|---|---|---|
| impact | Not complete until correct in the surrounding system; no duplicates; consequences known | Opening |
| impact | Any domain | Opening |
| impact | Grants no authority; precedence of project rules | Relationship (precedence is owned by the foundation) |
| impact | `sensemaking` and `natural-technical-language` boundaries | Relationship. The analysis-only exclusion was removed on purpose |
| impact | Establish current state and constraints; separate facts from assumptions | Reality and connections; the fact/assumption rule is in the foundation |
| impact | Connection map (consumers, contracts, environments, identities, data, delivery, recovery, ownership, existing coverage) | Reality and connections, all nine items |
| impact | Follow real connections; say when something isn't visible | Reality and connections |
| impact | Preserve legitimate behaviour and environment differences | While changing, extended to undocumented behaviour |
| impact | Adapt shared contracts consistently; equivalent paths stay equivalent | While changing |
| impact | Every element needed; remove redundancy; elements arriving from elsewhere; ask whether a new part belongs | While changing |
| impact | Step back on significant conflict; coherent correction over compensating patch | While changing |
| impact | Consequences in combination or over time | While changing |
| impact | Intended, accepted or not yet considered; record trade-offs | While changing |
| impact | Escalate scope, risk acceptance and stakeholder trade-offs | Proportion, authority and stopping |
| impact | Runtime section: walk the mechanism; gates that would fail; non-success paths; controlled first run | Runtime, deployment and platform behaviour, unchanged in substance |
| impact | Verify the result and connected behaviour by fitting means; state what remains unverified | Before calling it done |
| impact | Read the final result item by item | Before calling it done |
| impact | Never present unexecuted checks as passed | Foundation |
| impact | Report concisely; one line when there's no wider impact | Proportion, authority and stopping |
| impact | Proportion; investigate only plausible connections; stop; one well-aimed check; raise outside concerns once | Proportion, authority and stopping |
| impact | Standing principles | Spread across the sections above: minimal consistent changes and nothing redundant in While changing; people and ownership in People |
| integrity | Purpose and value; no change; total time to a trustworthy outcome | Purpose and value |
| integrity | Design correctness, invalid input | Design correctness |
| integrity | Trace what creates, transforms and relies on the thing | Merged into Reality and connections |
| integrity | Own the affected contract; report adjacent problems | While changing |
| integrity | Fix at origin; defect class | While changing |
| integrity | Try to invalidate guarantees; test guarantees | Before calling it done, now for implementers as well as reviewers |
| integrity | Review, Materiality, Proportion and authority, People | Same sections; materiality also names recoverability and undocumented behaviour |
| new | Source of truth before and after | Reality and connections |
| new | Diagnosing unexpected behaviour | Its own section, separate from change reasoning |
| new | When nothing is being changed | Its own section |

The review improvements planned for G4 (premise checking, falsifying one's own findings, burden of proof, production consequences, latent issues made reachable) are deliberately not part of this change.

## Evaluation and tightening

A separate evaluator checked the first merged draft against both old skills, statically and on fixtures. It found no contradictions and no rule lost outright. But the draft repeated rules within itself and against the foundation, stayed at about 92% of the combined length, and had dropped six small wordings that the table above did not record at the time: "report concisely", "uncertainty" in what must hold, "not an isolated symptom", runtime checks for changes under review, "no speculative investigations", and the examples of success evidence.

The skill was rewritten with each rule stated once and the six wordings restored. It is 1,593 words, against 1,946 for the two sources. The discussion section was made explicitly proportionate after the first draft produced the longest answer on the discussion fixture. Five new fixtures (13–17) cover what `system-impact` contributed. Fixtures 01 and 05 now run against real files, which resolves the G1 finding that they couldn't be exercised.

Results: `docs/evaluation/system-integrity/g3.md`.

## Before consolidation

The earlier `system-impact` skill began with implementation consequences. It grew to cover planning, review and decisions, following effects through consumers and runtime operations. Its method made trade-offs explicit, traced what gates actually checked, covered non-success paths and looked for redundant mechanisms and evidence. Its analysis-only exclusion left a gap for exploring consequences before a decision, and its treatment of diagnosis was limited. `system-integrity` already covered purpose, root cause, review and materiality. Consolidation paired those strengths with the more detailed consequence tracing.

The collection first brought in the locally maintained `system-impact` skill unchanged. The historical checks compared the two copies byte for byte and verified the installed link. One fresh headless Claude Code 2.1.308 session listed the skill once, loaded it and identified its title and last standing principle. That checked delivery in that setup. The standalone skill had no behavioural fixture suite. The later [consolidation evaluation](../evaluation/system-integrity/g3.md) tested the merged skill.
