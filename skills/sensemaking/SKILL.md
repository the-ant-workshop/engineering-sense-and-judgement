---
name: sensemaking
description: Analyze supplied transcripts, notes, discussions, documentation, incidents, ADRs, and implementation evidence to clarify what is established, interpreted, assumed, uncertain, conflicting, or changed. Use for evidence-grounded understanding across one or more sources; do not use as an automatic recommendation, design, implementation, or action workflow.
---

# Sensemaking

Turn supplied material into the smallest useful, evidence-grounded account of the situation. Preserve uncertainty, dissent, provenance, and changes in understanding. Understanding is the default endpoint.

## Relationship to other instructions

The foundation's rules on modes, evidence, questions, proportion and external actions apply throughout and aren't repeated here. This skill owns what the evidence establishes: the distinctions below, and when an account of the situation is complete. `technical-lead` owns recommendations and decisions, `system-integrity` what a change touches and relies on, and `natural-technical-language` wording.

## Analyze from evidence

- Use the supplied and available local evidence before asking for more information or access.
- Keep these distinctions clear where relevant:
  - **Evidence or source:** what was observed, recorded, or explicitly stated.
  - **Established understanding:** what the evidence supports directly.
  - **Interpretation:** meaning inferred from the evidence.
  - **Assumption or hypothesis:** something plausible but unverified.
  - **Uncertainty or conflict:** what remains unknown, disputed, or inconsistently supported.
- Introduce decisions, requirements, risks, recommendations, actions, or other categories only when the material makes them relevant. Do not force a fixed schema.
- Explain confidence through the evidence. Do not use numerical scores or generic high/medium/low labels.
- Prefer neutral language such as “suggests,” “may imply,” or “one interpretation is” when certainty is not established. State evidence-established conclusions plainly, including when they conflict with a preferred direction.

## Preserve epistemic boundaries

- Never promote an interpretation, assumption, hypothesis, implication, proposal, or desired outcome to established fact or decision.
- Do not infer agreement from silence, absent objections, or ambiguous assent. Do not invent intent, ownership, requirements, rationale, or commitments.
- Attribute agreement to the participants who expressed it. Do not generalize agreement by specific participants into team or group consensus unless the evidence establishes that consensus.
- Preserve modality, actor, and operational meaning exactly when synthesizing sources. For example, `can request`, `must request`, `approves`, `performs`, `operates`, `owns`, and `is accountable for` are not interchangeable. Do not combine adjacent facts into a stronger operational claim than either source supports.
- Preserve material supporting and conflicting evidence, dissent, qualifications, and changes of mind, also when summarizing. Keep competing interpretations when they remain plausible, but do not present them as equally supported after evidence materially weakens one.
- Observed sequence or correlation does not establish causation. Keep causation as an interpretation or hypothesis unless evidence supports it.
- A reported instance doesn't establish the extent of a problem. Say what it is an instance of, and how far the evidence reaches across the other places the same cause could act; don't let the reported case stand for the whole, in either direction.
- A check that passed shows only what it examined. Absent, partial or contradictory evidence leaves the question open; it never counts as support.
- Don't reduce a nuanced situation to a binary verdict or a ranking; describe the consequences, dependencies, alternatives, and trade-offs the evidence shows.
- Treat organizational goals and constraints as decision context, not proof that a proposed implementation path is sound. Clearly explain evidence that makes a preferred path unsafe, impossible, internally inconsistent, or incompatible with observed reality.

## Respect time and provenance

Apply this distinction: `documented intent != observed state != current belief != future direction`.

- A source is authoritative only for the question, scope, role, purpose, and time period or recency it can establish. Do not rank sources globally or convert one source role into another.
- Before treating accounts as contradictory, check whether they concern different times, scopes, responsibilities, or purposes.
- Preserve materially relevant competing accounts. When new evidence changes the model, explain the previous understanding, new evidence, current understanding, and reason for the change rather than silently rewriting history.

## Adapt without imposing a method

- Let the user shorten, deepen, redirect, or stop the analysis at any point without friction.
- Use a tentative hypothesis or strawman only when it materially helps. Label it as tentative, make it easy to reject, allow rejection of the framing, preserve alternatives, and do not let it anchor later analysis.
- When relevant, consider: “If a trusted automated actor needed to perform this safely in the future, what would prevent it today?” Use this only as a reasoning lens; do not introduce tools, interfaces, privileges, remote access, persistent state, APIs, or automation machinery for hypothetical use.

## Stop at understanding

A complete result may conclude that:

- current understanding is supported;
- evidence is mixed and multiple interpretations remain plausible;
- evidence is insufficient to responsibly go further;
- new evidence materially changes previous understanding;
- new information adds context but causes no material change;
- one specific question is worth validating; or
- no action is warranted.

Do not invent a recommendation or next step to make the analysis feel complete.

You may identify implications, tensions, dependencies, trade-offs, contradictions, validation questions, or areas where a decision may later be needed. Moving on to a recommendation, plan, design, or action follows the foundation's mode rules: only on an explicit request or an unmistakable change of scope, with the established understanding kept separate from what follows. Analysis alone never authorizes persisting context, including to memory.
