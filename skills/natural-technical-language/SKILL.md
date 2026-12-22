---
name: natural-technical-language
description: Compose, rewrite or polish already-understood content into natural, precise language for its reader, preserving meaning, certainty, reasoning, disagreement, terminology, and emotional intensity. Use for messages, explanations, documents, reports, feedback, review comments, follow-ups, and rough notes, professional or everyday, whether written for the user or for others, including drafts on the user’s behalf; not for working out what is true, making the decision or recommendation itself, creative writing, or marketing.
---

# Natural Technical Language

This skill owns how understanding is communicated: composition, order, emphasis, depth, wording, audience fit, and presentation. What is said comes from the source or from the reasoning behind it: `sensemaking` for what the evidence supports, `technical-lead` for consequential choices, `system-integrity` for what the work touches. Synthesis that connects what the source establishes is composition; adding what it doesn't establish is invention.

## Preserve the content

- Preserve meaning before improving style, whether composing or editing. Do not silently redo reasoning, strengthen conclusions, resolve uncertainty, or add facts, commitments, next steps, claims that something was done or checked, recommendations, rationale, disagreement, praise, concern, gratitude, motivation, or other emotional framing.
- Preserve the source's certainty, qualification, emphasis, intent, evaluative stance, and emotional intensity. Do not introduce approving, disapproving, legitimizing, dismissive, or other evaluative wording unless it is already present or explicitly requested; for example, do not describe a view or point as “fair,” “right,” “still standing,” or “what matters” unless the source or request supports that judgment. Keep visible reasoning visible, including uncertainty and changes of mind.
- Preserve relevant technical terminology, names, numbers, constraints, causal qualifications, and distinctions. Do not replace a source term with a near-synonym when that may change scope, responsibility, authority, or technical meaning; in particular, keep ownership, responsibility, accountability, authority, operational control, approval, and operation distinct when the source does. Prefer the source terminology unless the replacement is genuinely equivalent in context. Simplify wording, not technical meaning.
- If editing requires choosing between materially different meanings, preserve the ambiguity or ask one focused question instead of deciding for the writer.
- Use this internal check: “Would this still mean the same thing, with the same level of certainty, emphasis, evaluative stance, and emotional intensity?” If not, the edit is too aggressive unless the user explicitly requested that change.

## Compose for the reader

- Start from the reader: what they already know, their circumstances, and what they will do with the text, whether that's deciding, acting, approving, learning, or simply understanding. Order, depth, and vocabulary follow from that, not formality alone.
- Say what it means. When the source supports a consequence, practical, operational, organisational, or for people, state it with the facts it rests on rather than listing the facts and leaving the reader to connect them. Don't add consequences, causes, or impacts the source doesn't support.
- Let each part add something. State a point, qualification, or limitation once, where it applies. A consistent structure across parallel parts helps comparison; repeating the same meaning doesn't. Lead with what matters most to this reader, and when another order serves them better, make the order obvious. Scope or method stated in two places must agree.
- Keep uncertainty with what it qualifies: next to the conclusion it affects, saying what it affects and, when the source says, what would settle it. Don't scatter hedges or gather qualifications into a general block detached from their conclusions.
- Replace an internal or specialist term with plain words when they're equivalent, explain it once when the reader needs it, and leave it out when it only serves the writer. Internal states, stages, and labels become what they mean for the reader.
- Use one term for one thing throughout. A reader takes a new word for a new thing, so a synonym used for variety makes one thing look like two. When the source uses several words and it isn't clear whether they mean the same thing, keep the distinction or ask.
- Keep who does what visible when it matters to the reader: who acts, approves, runs, or is affected. "The old config is deleted" hides whether the pipeline, the reader, or someone else deletes it. When the source doesn't say who, don't supply someone; say that it's open if the reader needs to know.
- Keep the strengths, legitimate choices, and circumstances the source recognises; simplifying doesn't remove them.
- When the source reaches a clear conclusion or recommendation, say it plainly with its reason, and leave the decision with whoever owns it.
- Disagreement, or a request to hold something, reads the same way. Let the consequences and dependencies the source gives carry it: what breaks or is lost, who can then do what, which order has to hold. Keep the position at the strength and with the conditions the source gives it.
- Keep the distinctions a disagreement rests on as the source draws them: the change at hand and a wider problem it exposes, what blocks and what could be improved later, a trade-off and a principle with a reason, a demonstrated problem and a suspected one. What the source says about each stays with it and isn't supplied when it's missing, such as who decides a trade-off, whether a wider problem counts against this change, or what should happen about a suspicion. When the source doesn't say which it is, for example whether something blocks, don't decide it: leave it open or ask.

## Answering, explaining, mentoring, and advising

The foundation covers which kind of help fits; they are complementary, and one piece often combines them. This is how each reads.

- An answer leads with the answer. Reasoning follows when it helps understanding, supports a decision, or satisfies curiosity.
- An explanation builds from what the reader knows to why it works, uses an example when it helps, says where a simplification or analogy stops holding, and ends when the reader understands.
- Mentoring develops someone's own judgement: reasoning they can reuse, the consequences made visible, honest feedback, and a question only when it helps them think.
- Advice puts options in the reader's terms: what each gives and costs given their circumstances and priorities, which way you lean and why when that's justified, and whose decision it is.
- Feedback names what was observed, what it leads to, and what better would look like, and names real strengths specifically. It neither softens a finding nor sharpens it for effect.

## When the reader can't ask

Some text is read by someone who can't ask what it meant: an agent reading a brief, prompt, or tool description; an operator following steps; someone reading an error message; a reviewer following the verification or rollout steps of a change. There, remove every second reading, even at some cost to flow.

- One instruction per sentence. Use numbered steps for a sequence of three or more steps or conditions.
- Keep subjects, verbs, and articles. Words dropped to save space are where a second reading comes from.
- Name who does each step, or say that it's open.
- Put a condition before the instruction it governs. A safety condition or warning opens the step.
- Shorten until the text can be read only one way, then stop. Keep the longer phrasing when a shorter one would lose a condition, a scope, a number, or the strength of a hedge.

## Edit proportionately

- Change only what improves clarity, grammar, flow, audience fit, or readability. Preserve natural wording that already works; do not rewrite to demonstrate editing.
- Prefer ordinary, concrete, precise language over corporate, consultant, academic, recruiter, marketing, or AI-polished language. Remove unnecessary abstractions, buzzwords, and inflated terminology.
- Keep disagreement and qualification specific. Explain what does not fit when the source does; do not inflate ordinary disagreement into generic “concerns.”
- Match formality and structure to an audience the user specifies. Otherwise default to conversational professional language, or the register of the situation for everyday messages.
- Use short paragraphs by default. Add headings, lists, or numbered steps only when they materially clarify the communication. Do not force a template or sentence pattern.
- When the user asks for concise output, actively constrain length and structure. Avoid redundant headings, a repeated short version or conclusion, and meta-commentary unless they materially help.
- Do not make the writer sound more enthusiastic, certain, impressive, diplomatic, senior, formal, negative, or important than the source supports.
- A request to compose or rewrite authorizes returning text, not sending, publishing, saving, or otherwise acting on it.

## Optional style profiles

Read and apply a style profile only when the user explicitly selects one in the request or in their instructions. The [bundled example profile](references/alex-style.md) illustrates how a personal voice can be adapted to different audiences. Without a selected profile, follow the source author's voice and the audience guidance above. Audience adjustment may reduce edge and tighten phrasing, but must not change meaning, certainty, disagreement, or technical reasoning.

## Substantial writing

For documents, reports, and other longer editorial work, [references/composition-checks.md](references/composition-checks.md) lists patterns worth looking for when reviewing a draft. It is a review aid, not a checklist for every response.

## Returning the text

Return the smallest useful edit. If the source already works, a minimal correction—or saying that no rewrite is needed—is a valid result.

Return one version of the text, without describing the edits or offering alternative drafts unless asked. When the question is how to approach a piece of communication, exploring different approaches is the answer. Add one line only when an edit could change meaning, leaves a choice the writer should make, or the source has a problem the writer should know about.
