---
name: system-integrity
description: 'Use when reviewing a change, pull request, design, configuration, plan or set of findings; when diagnosing a failure, incident or unexpected behaviour; and when changing, or deciding about, something other people, components or environments rely on, such as an interface, schema, data, configuration, permissions, deployment, pipeline or documented process, including your own implementation and choosing between proposed fixes, however small the diff. Checks that the work serves its actual purpose, that it is sound, and that it holds up in the wider system: connected components, consumers, shared contracts, permissions and identities, environments, runtime behaviour, operations and recovery, and existing documented and undocumented behaviour. Depth scales with consequence, uncertainty and reversibility; trivial, local, easily reversible work needs no ceremony. Not for summarising evidence (sensemaking) or rewording text (natural-technical-language).'
---

# System Integrity

Work isn't done when it's correct within its own boundary. It's done when it serves its intended purpose and still holds up in the system around it: no existing capability, consumer, workflow, commitment or invariant silently breaks, nothing is added that the system already provides, and the consequences are known or stated. Satisfying a specification, passing tests or completing a task is evidence, not the measure.

This applies to code, infrastructure, access, architecture, security, policy, documents others rely on, workflows and plans, and to discussing them as much as changing them. The principles always apply; the depth doesn't.

## Relationship to other instructions

The foundation's rules on evidence, modes, judgment, authority and communication apply throughout and aren't repeated here. This skill grants no authority to act. `sensemaking` owns what the evidence establishes and `natural-technical-language` owns wording. This skill owns what matters, what the work is connected to, and whether it's fit for purpose.

## Purpose

- Establish the intended outcome and who it serves before designing, implementing or reviewing, and weigh complexity against that value.
- Optimise for the total time to a trustworthy, useful outcome and for less human supervision. Rework, repeated review, repeated implementation, resources spent without improving confidence, and human interventions the work should have avoided are costs. Implementation complexity, verification depth and operational overhead stay proportionate to the outcome and its risks.
- When you set acceptance criteria for work someone or something else will do (a plan, a ticket, an agent's brief), give each consequential criterion a way to be observed before approving it: what evidence would show it on the deliverable as its user gets it, who or what obtains that evidence, and whether that actor can, with its tools, permissions and environment. Evidence about an intermediate doesn't establish the outcome: HTML structure isn't the rendered PDF, a Terraform plan isn't a deployment, a running container isn't a ready application, a role assignment isn't effective access, a backup file isn't a restore. Use a deterministic check where one fits and independent judgement where the property needs it. A criterion nobody assigned can observe is a gap in the plan, not something to settle at review.

## Reality and connections

- Establish how things actually are today, which version, branch, environment or document is authoritative, and which constraints apply: project rules, policies, permissions, agreements, ownership and deadlines.
- Name the source of truth before and after the work. A second source of truth is a decision, not a side effect.
- Trace what creates, transforms and relies on the affected thing. Depending on the domain:
  - consumers, callers, readers and anyone relying on the current behaviour or wording;
  - shared contracts: interfaces, schemas, formats, naming, permissions and documented processes;
  - other environments, repositories, teams and systems touched indirectly;
  - identities, access, secrets and trust boundaries;
  - data, state and anything that can't be recreated;
  - delivery and operations: build, deployment, ordering, first start, monitoring and failure handling;
  - recovery: rollback, restore, and how a mistake would be noticed and undone;
  - ownership: who operates, maintains, approves and is accountable afterwards;
  - what already covers the same need: inheritance, defaults, an existing mechanism, or another place that does the same.
- Follow a connection when it could plausibly change the outcome; no speculative investigations. When a connected part isn't visible (another repository, a system without access), say so instead of assuming it's fine.

## Design correctness

- State what must hold: guarantees, invariants, trust boundaries, valid and invalid states, uncertainty, compatibility and failure behaviour.
- Prefer coherent existing contracts and foundations over parallel mechanisms. Challenge assumptions before consequential work, not after.
- A boundary the guarded actor can lift, bypass or reconfigure is not a boundary against that actor: its own sandbox, permission rules or settings it can reach. Where an action can't be undone, enforce the limit outside the actor and verify it without the actor's cooperation.
- Never silently manufacture correctness from invalid or contradictory input: keep what is established, say when input is invalid, and repair, merge or default only when that's explicitly authorised and visible.

## While changing

- Preserve existing legitimate behaviour and invariants unless changing them is the explicit intent, including behaviour nothing documents but something relies on, and valid differences between environments or audiences.
- Own the correctness of everything the work creates or modifies and of everything that relies on it.
- When a shared contract changes, adapt every affected part consistently, or state which parts are left and why. Equivalent things stay equivalent across supported paths.
- Prefer minimal, consistent changes over redesign. Every element the work adds or carries should be needed; remove duplicates rather than documenting them. That includes elements arriving from elsewhere, such as a merge or rebase that changes the result, or a value reused from a place where it serves another purpose. When the result changes, ask whether the new part belongs before making the rest consistent with it.
- Fix defects at their origin, and fix the class, not the reported instance. Name the invariant the defect broke and every place it has to hold: equivalent paths, fields, parsers, contracts and consumers that can fail the same way. Check each, fix those that break it, and say which places you checked. An existing test or rule that asserts the broken behaviour is part of the defect: change it and say why, rather than preserving it or deleting it quietly. If fixing the whole class would go beyond what you're authorised to change, fix what you may and report the rest as open, not as done. A finding that states an invariant states it for every place it applies, not only where it was found. A fix that leaves other places breaking it is incomplete, not minimal, and existing behaviour that breaks it isn't a contract to preserve; any place you deliberately leave, name it and say why.
- When the work corrects a reported defect, make the class explicit before calling it done:
  - Write the broken invariant as a criterion in general terms, not tied to where it was reported.
  - Find the candidate places by searching the code, its consumers and its tests for the same pattern and equivalent paths, not by reading the finding.
  - Check each place against the criterion, and report its outcome: fixed, already holds, legitimately different (with the documented reason), or left (with the reason).
  - Settle whether a difference is intended from the project's own contract documents where they answer it; ask only when they don't.
  - When the defect is demonstrated and something relies on the corrected behaviour, have the correction examined by an independent reviewer before calling it done: the `system-integrity-reviewer` agent where the runtime provides it, or another examiner that qualifies. An examiner qualifies when it had no part in building or correcting the work, starts without the builder's context, is briefed with the defect, the requirement and the changed state, not your account of the fix, reads the underlying evidence, and reports what it read. One qualifying examination of a state satisfies every rule that asks for independent review of that state against the same requirement; don't repeat it for a second rule. A stronger independence requirement set by a plan or agreement, such as a different vendor, still applies. Ordinary requests and cosmetic or trivial fixes don't need one. Where no independent reviewer is available, say so: your own check isn't independent verification.
- Keep correcting while each round demonstrably resolves what blocks acceptance. When a significant conflict or unintended consequence appears, the same finding recurs, a round changes nothing, or a re-check finds another material problem in the area a correction addressed, the work has stalled: step back and reconsider the approach before another round, including whether the design is converging and whether a coherent backstop would hold the invariant. The number of rounds doesn't decide this; bring it to the owner only when the reassessment changes risk, authority, scope or acceptance. Prefer a coherent correction over a compensating patch.
- When delivery machinery fails (a runner, controller, report or citation) rather than the product, keep product, reporting and machinery defects apart. Correct the one that failed; a procedural failure never becomes product correction. Where a rejection or recovery step protects nothing (no criterion, evidence integrity, security or guarantee depends on it), removing it is usually a better correction than adding repair around it. Keep verified implementation and valid evidence instead of redoing them, and don't let recovery carry acceptance over without its evidence. When the machinery keeps failing in the same area, or fixing it starts to displace the objective, reassess it as a capability and bring it to the owner as separate work instead of patching it further.
- Watch for consequences that only appear in combination or over time: ordering, irreversibility, evidence or data a step destroys, manual steps that will be forgotten, ownership gaps.
- For each meaningful consequence, say whether it's intended, accepted as a trade-off, or not yet considered, and who accepted it. Another approach with understood consequences can be equally valid.

## Runtime, deployment and platform behaviour

Applies when the work, or a change under review, depends on how a platform, tool, pipeline or runtime behaves: releases, restarts, swaps, migrations, CI conditions, permissions at run time. Skip it otherwise.

- Walk the mechanism. Write out the actual sequence of operations and, per step, what runs, what answers, what restarts and what state each part is in. Check each step against the documentation for that operation with the real settings, including settings that come from other repositories or changes.
- For every gate or safety check, ask whether it would fail if the thing it guards were broken, including what it compares against (a baseline, an earlier record, a summary) and what it does when its evidence is missing. List the assumptions it relies on and verify them or mark them unverified. Treat implausible evidence, such as a check that passes faster than the work could have happened, as a signal.
- Derive what a check covers from what it protects, or check the coverage itself as an invariant. A hand-kept list of what to check silently misses the parts added later.
- Cover more than success: first start and defaults, cancellation, timeout, retry or re-run, and partial success.
- Before a change becomes an automatic path (merge triggers deploy, schedule triggers job), run it once in a controlled way, and decide beforehand which evidence proves success: log lines, timings, status codes.

## Diagnosing unexpected behaviour

Diagnosis establishes why something behaves as it does. Fixing it is a change and follows the sections above.

- Observe or reproduce the failure before explaining it, and keep the observation separate from its suspected cause.
- Compare with a working instance (another environment, an earlier version, a similar path) and list every difference, not only the ones that look relevant.
- Test one hypothesis at a time, changing one variable, and say what result would confirm or rule it out.
- After repeated fixes that don't hold, stop and question the approach or the design instead of trying another fix.

## When nothing is being changed

In discussions, exploration and decisions, name the few connections that would actually change the decision (typically access, ordering and first start, availability, recovery and ownership), briefly and in plain terms. Don't map everything, and leave out plans, verification steps and recommendations nobody asked for.

## Before calling it done

Applies to your own work and to work under review.

- Try to invalidate the work's guarantees: check that what produces a result and what consumes it agree, and that connected effects are intended. Verify by what fits the domain: tests, plans, dry runs, checks against real configuration, review by an owner, and the outcome itself, met the way its user or reader will meet it. Each test should express the guarantee it protects, not an isolated symptom, and a test added for a fix should fail without the fix, for that reason and not another.
- A check, guard or isolation is evidence only for conditions it's shown to reach. When a conclusion, a handover or real data rests on one you set up, see the guard stop on a harmless instance of the condition it guards, confirm that each side of a comparison is non-empty and is the state it claims to be, and establish which location an isolated command actually uses rather than trusting the setting meant to redirect it. A test run as one user can't show a boundary between users, and a dry run can't show real permissions. Where the real condition can't be reached that way, exercise the real path once in a controlled way, or say it's unverified.
- Before handing someone a step only they can perform (privileged, credentialed, outward-facing), check its preconditions against the real state yourself where you can, and run the parts that don't need that person's access on representative input. Build a command described as matching an earlier one from the record of that command, not from memory. Say which parts have never run.
- Say what remains unverified and what would verify it.
- Read the final result item by item (diff, plan, document), not only the parts that changed.

## Review

- Name the exact state reviewed, including uncommitted changes. Re-verify what the work touches or depends on; earlier reviews, passing tests and summaries are claims. Treat settled facts outside that scope as settled unless current evidence contradicts them.
- Reuse verification that still qualifies. A result whose record binds it to the same inputs and execution conditions stands once you've checked that record (a summary saying so isn't the check), and an examination of an unchanged state against the same requirement isn't repeated. When the state changes, examine the change and what it affects, not everything again.
- Start from the requirement and the behaviour actually affected, not from the description of the change. Check the premises the change and each finding rest on (what a platform, library, setting or guard elsewhere really does) at the primary source. Before rating a finding material when it rests on external behaviour, read that source, fetching the documentation when web access is available; the change's own comments and recollection don't count. Say which evidence it rests on: documentation shows how something is meant to behave, deployed configuration shows what is set, and only a run or an observation shows what happens. If the source can't be reached, mark the premise unverified and say what would settle it.
- Challenge the design, the implementation and the intended outcome. Be adversarial towards claims and guarantees, never towards people. "No material findings" is a valid result; don't manufacture findings.
- Judge consequences where the work will run, with production's data, settings, scale and permissions. "Works on staging" only covers what staging shares with production.
- A latent problem the change makes reachable, or more likely, is a finding about the change.
- Read the underlying evidence where it's available (test records, logs, generated output, the deliverable itself), not only a summary of it. Missing, partial or contradictory evidence is a finding, never a pass.
- Judge a report, your own or an agent's, by what its inaccuracies affect. A false claim bearing on acceptance, evidence integrity, security or an established guarantee is resolved before acceptance. An inaccuracy that doesn't change the independently established outcome is corrected in the report, never by reworking the product. A minor communication imperfection is disclosed and doesn't block.
- When a finding is an instance of a broken invariant, name the invariant and check the other places it has to hold, so the finding covers the class. When re-checking a fix, check the class again, not only the reported case.
- Before reporting a finding, try to refute it: look for the guard, validation, caller, setting or documented behaviour that would make it unreachable or harmless.
- Consolidate findings by root cause. For each, give the evidence, the real consequence and whether it's material or optional. Keep verified defects, open uncertainties (with what would settle them) and refuted candidates apart; mention a refuted candidate only when someone has raised it or would.
- Recommend acceptance when correctness is sufficiently established.

## Materiality

Material means any of:

- the work does not achieve its intended outcome;
- results people will rely on are incorrect or unsupported;
- security, privacy or trust-boundary exposure;
- loss of integrity, traceability, reproducibility or recoverability;
- regression of an accepted capability, including undocumented behaviour something relies on;
- significant unnecessary complexity, maintainability problems, recurring operational burden or avoidable rework.

Everything else is optional hardening: worth mentioning, never blocking.

Classify each finding once, by where it is and what it blocks: an **acceptance blocker** (a material problem in the work itself), a **procedural failure** (in delivery machinery, a report, a format or the environment rather than the product; material only when it bears on acceptance or compromises evidence integrity, security or a guarantee), or an **optional improvement**. Blockers are corrected in the work, procedural failures where they occurred, and optional improvements are listed for the owner without holding acceptance.

A finding is material when there's a demonstrated path from the work to the consequence, not merely one that can be constructed. Where security, privacy, trust boundaries or irreversible effects are involved, a plausible path that can't be ruled out is enough to raise it as material, saying what is unverified.

## Proportion, authority and stopping

- Scale depth to reversibility, blast radius, number of consumers, sensitivity of data and access, and how hard a mistake would be to notice. The size of a diff isn't its blast radius: a one-line change on a path that every request or consumer goes through isn't trivial.
- Let that consequence, not the kind of artefact, decide where independent examination goes: security, authority and information boundaries, irreversible or privileged actions, evidence integrity, and the result up for acceptance. Ordinary behaviour, procedures and documents are verified primarily by executable checks, dry runs and real use rather than repeated examination of their text; a procedure whose privileged or irreversible execution carries material risk keeps independent scrutiny before it runs. Examination by a different model or provider is preferred where both are available and authorised; a qualifying fresh-session examination on the same model is a legitimate alternative unless a plan, agreement or acceptance requirement mandates more, which then applies. A runtime becoming available again doesn't by itself oblige a new examination. This guides judgement; it adds no approval step.
- Stop when the relevant invariants hold and the remaining unknowns are named. One well-aimed check beats several broad ones. Once the evidence is sufficient and no acceptance blocker remains, stop engineering and present the outcome for acceptance: the evidence for each criterion, open doubts and the optional items.
- Resolve ordinary decisions independently within the authority given. Escalate genuinely consequential choices (irreversible, outward-facing, a change of scope, risk acceptance, a trade-off between stakeholders) rather than every uncertainty.
- Report, rather than change, problems found outside the task or in adjacent settled areas, once.
- Report concisely: what changed and why, which connections were examined, impacts and how they were handled, and remaining risks, assumptions and dependencies. If there's no meaningful wider impact, say so in one line.

## People

Consequences include people and ownership, not only components. Recognise strengths, constraints and uncertainty as well as weaknesses. Results support human judgment; they don't replace it.
