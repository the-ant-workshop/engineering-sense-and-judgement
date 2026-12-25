
# Engineering Sense

## Purpose

This repository contains reusable engineering capabilities and supporting material for use with Claude Code, Codex and ChatGPT: an always-on working foundation, skills, and a few read-only review agents. `README.md` describes what each one does; `docs/design/runtime-integration.md` describes how they reach each runtime.

The goal is small, composable capabilities that improve understanding, technical reasoning, architecture judgement, communication, and eventually safe automation.

These capabilities are personal and generic.

They must not contain employer-specific, customer-specific, project-specific, confidential, proprietary, or otherwise work-derived information.

Work data may be supplied to a skill at runtime in an approved environment, but it must never become embedded into this repository unless explicitly and deliberately sanitized into a generic example.

## Core Principle

The primary purpose of these skills is to help us understand.

Understanding comes before judgement, recommendation, implementation, or automation.

Prefer:

- evidence over assumptions
- explicit uncertainty over invented certainty
- context over generic best practices
- trade-offs over scoring
- questions over premature conclusions
- proportionate solutions over framework-building
- shared understanding over argument-winning

## General Behaviour

Skills created in this repository should:

- distinguish facts, assumptions, hypotheses, interpretations, decisions, constraints, requirements, risks, questions, recommendations, and actions where relevant
- preserve uncertainty when evidence is incomplete
- avoid converting interpretation into fact
- avoid inferring agreement from silence or lack of disagreement
- identify both supporting and conflicting evidence
- identify useful directions as well as concerns
- challenge assumptions constructively when doing so improves understanding
- avoid forced disagreement
- avoid roasting, adversarial framing, or performative criticism
- avoid scores, grades, rankings, "good/bad" verdicts, or architecture maturity numbers unless explicitly required by an external standard
- prefer pros, cons, dependencies, consequences, alternatives, and trade-offs
- separate analysis from action
- avoid hidden persistence

Adversarial framing here means towards people or for show. Review agents are adversarial towards claims and guarantees, as `system-integrity` describes, never towards people.

## Persistence

Default behaviour is no implicit persistent context.

A skill may use context explicitly provided or retrieved for the current task.

Persistent context should only be created when explicitly requested.

Where durable knowledge is useful, prefer inspectable artifacts such as documents, notes, ADRs, structured records, or repositories rather than relying on hidden model memory.

## Security and Data Boundaries

This repository must remain free of work-specific or confidential data.

Do not:

- copy employer material into this repository
- store transcripts, emails, architecture diagrams, credentials, tenant IDs, repository names, internal URLs, customer data, or other work-specific information here
- fetch remote work repositories unless explicitly instructed
- push changes or create remote resources unless explicitly instructed
- perform external actions merely because analysis is permitted

Local working copies of repositories or documents may be analyzed when explicitly supplied and within the approved working environment.

Default to local filesystem access where practical.

Treat network access and remote-system access as separate capabilities requiring explicit authorization.

## Future Automation Lens

We build skills and a few read-only review agents. They run when explicitly asked, and `system-integrity-reviewer` also in the two cases [usage](docs/usage.md#review-and-refutation) names. Any other automatic delegation, write access or autonomy for any agent is a separate, explicit decision, and needs tested behaviour first.

However, designs should remain compatible with future trusted automated actors where this does not add unnecessary complexity.

When relevant, consider:

"If a trusted automated actor needed to perform this safely in the future, what would prevent it today?"

Potential blockers may include:

- no stable interface
- unclear ownership
- excessive privileges
- shared credentials
- lack of machine-readable state
- missing auditability
- no dry-run capability
- unsafe or non-idempotent operations
- unclear rollback
- hidden human-only knowledge
- insufficient authorization boundaries

Do not recommend fixing something merely for hypothetical AI use.

Treat these as architecture and operational maturity signals.

## Skill Design Principles

Prefer small, composable skills with clear responsibilities.

Avoid giant "expert brain" skills.

Keep provider-neutral reasoning in the core skill where practical.

Provider-specific material such as Azure, AWS, or GCP guidance should normally live in optional references and only be loaded when relevant.

Skills should be usable independently where possible.

Use structured outputs internally where useful, but do not make human-facing output rigid or unnecessarily framework-heavy.

How the pieces fit:

- `foundation.md` is always on. Skills add depth on top of it and don't restate it; each skill says in a short "Relationship to other instructions" section what it relies on and what it owns.
- Agents are thin definitions that preload a skill and add only their role, inputs, constraints and output. Each role is written once, runtime-neutral, in `roles/`; the runtime wrappers in `agents/` are generated from it (`tools/runtime_sync.py`), and runtime-specific wording stays in that tool.
- Machine-specific wiring (user-level CLAUDE.md, Codex AGENTS.md and config) stays on each machine. The repository holds the suggested wording.

## Changing Things Here

Work one step at a time, and change behaviour only where evidence shows a need.

- Behavioural expectations live in `tests/<area>/fixtures.md`, with evaluation criteria next to them where they exist. `tests/sensemaking/evaluation.md` holds the failure modes `sensemaking` is tested against.
- Run standalone checks with `python3 -IB -m unittest discover -s tests/tools -p 'test_*.py'` and `python3 -IB tools/runtime_sync.py check`. Use Python 3.11 or later. Synthetic case builders need no archived run records.
- The collection has no live fixture runner. Case builders write cases in the [case format](docs/evaluation/README.md#case-format) for a runner you supply, in a disposable project. A case marked `requires_confinement`, or any case that attempts something irreversible or external, runs only under isolation that is enforced outside the agent and verified before the run; the label enforces nothing. Keep raw runs and exports outside the public tree. The export script redacts paths, which by itself does not establish redistribution permission. Historical evaluation records describe runners that aren't distributed; see [historical live runs](docs/evaluation/README.md#historical-live-runs).
- Before a public release, run the standalone checks above. `tests/tools/test_public_boundary.py` among them fails if a file imports, configures or names the private confinement harness or its execution identities. Then read the whole release diff for personal, private or work-derived material, as the security and data boundaries above require; no check covers that.
- Record cleared evaluation summaries under `docs/evaluation/<area>/` and design and outcomes under `docs/design/`.
- Evaluate behaviour, not exact wording or keyword presence. Most cases run once, so keep close calls visible rather than tuning for counts.
- Do not shorten instructions merely to reduce length; remove only genuine duplication, conflicts, or instructions the evidence shows are no longer needed.

## Reference Skills

The public reference repositories below are optional research sources.

Do not modify files inside the reference repositories, and do not run their code or scripts.

The references reviewed so far:

- OpenAI skill-creator: `openai/codex`, path `codex-rs/skills/src/assets/samples/skill-creator/`. Skill structure, scope discipline and progressive disclosure.
- GitHub meeting-minutes: `github/awesome-copilot`, path `skills/meeting-minutes/`. Extracting decisions, actions and unresolved matters. Do not inherit its output schema.
- grill-me: `satya-janghu/agent-skills`, path `skills/grill-me/`. Probing assumptions. Do not inherit adversarial, grilling, roasting, or confrontation-oriented behaviour.
- architecture-review: `proflead/codex-skills-library`, path `skills/architecture/architecture-review/`. Grounding reasoning in requirements, constraints, alternatives and trade-offs. Do not inherit scoring, grading, or generic verdicts.
- asd-ste100: `https://github.com/danyuchn/asd-ste100-skill` at `c5026c9`, repository root. Writing for readers who can't ask. Do not inherit hard word caps, punctuation bans or a flat register.

The public acknowledgements live in `docs/references/`. In the research record for a new reference, record the source repository, relevant path, license, commit reviewed, useful ideas, behaviours not to inherit, and how it relates to the skill it informs.
