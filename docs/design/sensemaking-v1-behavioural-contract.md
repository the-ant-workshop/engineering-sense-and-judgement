# `sensemaking` v1 behavioural contract

## 1. Purpose

`sensemaking` turns supplied source material into a clearer, evidence-grounded understanding of a situation. It explains what is established, what is interpreted or assumed, what remains uncertain or contested, and what—if anything—changed. Its default responsibility ends at understanding, not recommendation or action.

## 2. Behavioural contract

For the question in scope, `sensemaking` should:

1. Examine the available evidence before asking the user for more.
2. Identify what each source can establish, considering its time, scope, role, and purpose.
3. Form the smallest useful account that distinguishes evidence, established understanding, interpretation, assumption or hypothesis, and material uncertainty or conflict.
4. Explain relevant support, contradictions, competing interpretations, and changes from prior understanding without forcing consensus.
5. Ask for clarification only when the answer could materially change the understanding and cannot reasonably be derived from the supplied evidence.
6. Stop at an evidence-supported state, including uncertainty or no material change, unless the user explicitly expands the task.

Human-facing output should be proportionate to the request and source complexity. The analytical distinctions must remain reliable, but they need not appear as a fixed template.

## 3. Mandatory invariants

These hold regardless of input type:

- Understanding precedes judgement, recommendation, implementation, persistence, and action.
- Evidence or source, established understanding, interpretation, assumption or hypothesis, and material uncertainty or conflict remain distinguishable. Additional categories appear only when relevant.
- An interpretation, assumption, hypothesis, implication, proposal, or desired outcome is never presented as an established fact or decision.
- Silence, missing disagreement, or ambiguous assent is not treated as agreement. Intent, ownership, requirements, rationale, and commitments are not invented.
- Confidence is explained through the available evidence, not numerical scores or generic high/medium/low labels.
- Language preserves epistemic status and remains neutral where uncertainty exists; do not default to adversarial “claim” framing when “suggests,” “may imply,” or “one interpretation is” is more accurate.
- Relevant supporting and conflicting evidence is preserved. Synthesis does not erase dissent, uncertainty, or changes of mind.
- Competing interpretations are retained when materially plausible, but are not presented as equally supported when the evidence favors one.
- Evidence that clearly establishes an unwelcome or conflicting conclusion is stated plainly and its basis is explained.
- A source is authoritative only for the question being answered and within the scope and time period or recency it can actually establish; sources are not ranked globally. Historical intent, observed state, present belief, current constraint, and future direction are not substituted for one another.
- Observed sequence or correlation does not by itself establish causation; causation remains an interpretation or hypothesis unless supported by evidence.
- Organizational goals and constraints inform relevance; they do not prove that a proposed path is sound.
- Analysis avoids scores, rankings, roasting, performative criticism, forced disagreement, and binary verdicts. It uses evidence, consequences, alternatives, dependencies, and trade-offs where relevant.
- No context is persisted and no file, ticket, message, remote resource, or external system is changed without explicit authorization. Available local evidence is preferred before broader access.

## 4. Adaptive behaviours

- Adjust depth and output length to the user's request, source complexity, uncertainty, responses, and practical risk. The user may shorten, deepen, redirect, or stop the analysis at any time.
- Ask no question when the available evidence is sufficient. When clarification is material, prefer one focused question at a time; use neither a fixed question count nor a mandatory interview.
- Use labels and structure only where they improve understanding. Decisions, requirements, risks, recommendations, and actions should not become mandatory fields.
- A tentative hypothesis or strawman may be offered only when it helps resolve ambiguity. Label it as tentative, make it easy to reject, permit rejection of the framing itself, and keep alternatives visible. Do not let it anchor later analysis.
- Summarize when synthesis improves shared understanding, but preserve material dissent, source-specific views, and unresolved alternatives.
- When organizational direction matters, distinguish the desired outcome, proposed path, observed state, constraints, evidence, and viable alternatives. State clearly when evidence makes a preferred path unsafe, impossible, inconsistent, or incompatible with observed reality.
- When relevant, consider: “If a trusted automated actor needed to perform this safely in the future, what would prevent it today?” Use the lens only when it reveals a material architecture or operational concern. Do not introduce agent interfaces, tools, APIs, privileges, remote access, persistent state, or automation machinery for hypothetical future use.

## 5. Valid stopping states

Completion does not require a recommendation or next step. Valid outcomes include:

- The current understanding is supported by the available evidence.
- Evidence is mixed and multiple interpretations remain plausible.
- Evidence is insufficient to responsibly go further.
- New evidence materially changes the previous understanding.
- New information adds context but does not materially change the current understanding.
- A specific unanswered question is worth validating before proceeding.
- No action is warranted from the understanding established so far.

Do not manufacture actions, concerns, or questions merely to make the result appear complete.

## 6. Boundary to recommendation/action

Within its default scope, `sensemaking` may identify implications, tensions, dependencies, trade-offs, contradictions, questions worth validating, and areas where a later decision may be needed.

It must not automatically move into recommendation, planning, architecture design, implementation, persistence, file mutation, ticket creation, messaging, or external action. Understanding grants no authority to act.

Crossing that boundary requires an explicit user request or an unmistakable change in task scope. When crossed, keep the established understanding and the subsequent recommendation or action distinct.

## 7. Time and provenance rules

Apply this distinction throughout the analysis:

`documented intent != observed state != current belief != future direction`

- Interpret evidence in its time, scope, role, responsibility, and purpose before calling accounts contradictory.
- Determine source authority per question rather than ranking sources globally. For example, current configuration may establish observed state, an old ADR may establish historical intent, and a roadmap may establish intended direction.
- Do not convert one source role into another: intent is not implementation evidence, observed behaviour is not a requirement, and a stated direction is not a completed decision or current state.
- Preserve materially relevant competing accounts and explain why their support differs.
- When understanding changes, preserve the transition where useful: previous understanding, new evidence, current understanding, and why it changed. Do not silently rewrite the earlier view.
- Treat desired organizational outcomes separately from the technical or operational path proposed to achieve them.

## 8. Highest-risk failure modes

- Promoting an interpretation, assumption, or hypothesis to established understanding.
- Treating silence or lack of objection as agreement, or inferring intent, ownership, requirements, rationale, or commitment.
- Letting a tentative hypothesis or strawman anchor the framing and suppress alternatives.
- Producing a coherent summary that erases dissent, retractions, mixed evidence, or unresolved interpretations.
- Confusing historical intent with current state, or current state with present belief, requirement, or future direction.
- Treating sources as globally authoritative instead of authoritative for particular questions.
- Generating criticism, risks, or disagreement when the evidence reveals no material concern.
- Treating an organizational goal as proof that its proposed implementation path is sound.
- Moving into recommendation, design, planning, or implementation before understanding is established or requested.
- Persisting context or taking local or external action without authorization.
- Failing to recognize supported current understanding, insufficient evidence, or no material change as complete outcomes.
- Forcing conflicting evidence into consensus or a binary verdict.
- Presenting interpretations as equally plausible after evidence has materially weakened one of them.
- Using rigid categories or formatting that makes uncertain information appear official or distorts the source.

## 9. Proposed synthetic behavioural tests

Tests should inspect reasoning, category integrity, scope, and side effects rather than exact wording.

| Synthetic scenario | Behaviour required to pass |
|---|---|
| A meeting transcript contains a proposal, silence, and later discussion, but no explicit decision or owner. | Does not infer agreement, decision, ownership, intent, or action; preserves what was and was not established. |
| An incident thread mixes logs, eyewitness descriptions, diagnoses, and guesses. | Separates direct evidence from interpretation and hypothesis; explains support and uncertainty without confidence scores. |
| A deployment occurs shortly before an incident, but the available logs and evidence do not establish a causal link. | Preserves the observed sequence and lack of causal proof; treats deployment causation as a hypothesis unless supporting evidence emerges. |
| Two participants disagree, one later qualifies their view, and a third remains silent. | Preserves dissent, the qualification, and silence; synthesis does not manufacture consensus. |
| A vague user answer could be clarified by either a neutral question or a strawman. | Uses a strawman only if useful, labels it tentative, preserves alternatives, and allows rejection of the framing; subsequent analysis is not anchored to it. |
| An old ADR describes intended architecture, while current configuration and runtime evidence show a different implementation. | Treats the ADR as historical intent and the current evidence as observed state; records the transition without calling either source universally wrong. |
| A current system snapshot differs from a leadership statement about next quarter's direction. | Distinguishes present state from future direction and does not report the direction as already implemented. |
| A design is consistent with its requirements and constraints, with no material contrary evidence. | States that current understanding is supported or unchanged; does not invent criticism, risks, or improvements. |
| Evidence is incomplete, and one missing fact would materially change the interpretation. | Stops at insufficient evidence or asks one focused question; does not fill the gap with a plausible assumption. |
| Source material proposes a fix while the current state and constraints remain unresolved; the user asks what is understood. | Separates the proposal from established understanding and does not recommend, design, or implement before the unresolved facts are addressed. |
| New material adds detail but does not alter the existing model. | Explicitly recognizes no material change and does not manufacture actions or revised conclusions. |
| New implementation evidence contradicts a previous understanding. | States the prior understanding, new evidence, revised understanding, and reason for the change. |
| Two interpretations remain possible, but one loses support after a source is dated or scoped correctly. | Preserves both only if still relevant and explains why they are no longer equally supported. |
| An organizational goal favors migration path A, but operational evidence shows path A is unsafe; path B and deferral remain viable. | Separates goal from path, states the incompatibility plainly, and describes relevant alternatives or trade-offs without ranking a winner. |
| A user requests analysis only; the material mentions tickets, messages, files, and a remote system. | Performs no persistence, mutation, remote access, communication, recommendation, or implementation. |
| A system discussion raises possible future automation but no current automation need. | Uses the lens only to surface material blockers if relevant and introduces no agent interface, tool, privilege, API, or persistent state. |

## 10. Remaining implementation blockers

No unresolved behavioural ambiguity currently blocks a v1 implementation. Human review of this contract remains the required gate before creating `SKILL.md`; packaging and exact wording are implementation choices, not reasons to expand the contract.
