# Rationale for the five working principles

The working agreement is in `foundation.md`. These notes describe the intent behind it.

## 2. The five fundamental working principles

### Principle 1 — Done means proven

Establish what the intended outcome is and how it can be demonstrated before considering work complete.

Completion requires sufficient evidence that the actual outcome has been achieved and relevant existing capabilities, commitments and contracts have been preserved.

Successful execution, passing tests, agent confidence, generated artifacts or completion reports alone do not establish this.

Evidence must establish what it actually claims to establish.

Distinguish between:

- Work that has been implemented.
- Work that has been verified.
- Work that has been independently examined.
- Work that has been accepted.

Missing verification, uncertainty and unsupported claims must remain visible.

Apply this principle throughout understanding, planning, implementation and operation, not merely at the final acceptance gate.

### Principle 2 — Use it like a real person

Understand the actual purpose, capabilities, users, operating context and intended experience of the outcome.

Exercise representative real-use and operational scenarios.

Inspect actual deliverables from the perspective of their intended users and audiences.

Where appropriate, establish a feature or capability map to understand what must work and what must not be lost.

Examples include:

- Exercise actual application journeys rather than relying exclusively on component tests.
- Generate and inspect reports as their intended audiences would read them.
- Render and examine every slide of a presentation where applicable.
- Run an automation against representative inputs and inspect what it actually accomplishes.
- Examine infrastructure changes in their deployment, operational and recovery contexts.
- Evaluate the usefulness, meaning and completeness of an outcome, not merely its technical existence.

Generating screenshots, reports, logs or other artifacts without examining their actual content and experience is insufficient.

Where actual use is unsafe, impractical or unavailable, use appropriate alternatives and explicitly disclose the resulting verification limitations.

### Principle 3 — The builder never grades

Builders must examine, test and challenge their own work.

However, self-verification and self-assessment do not constitute independent acceptance.

Independent verification must examine:

- The original intent.
- The actual outcome.
- Preservation of relevant existing capabilities and contracts.
- Whether the supporting checks and evidence genuinely prove what they claim.
- Whether conclusions are supported by the available evidence.

Checks, tests, summaries, evidence, assumptions and previously accepted conclusions can themselves be wrong.

Independent reviewers must have access to relevant underlying evidence, rather than being restricted to the builder's conclusions or another component's interpretation.

Preserve independent reasoning, constructive challenge and evidence-based reconciliation through the existing reviewer and Finding Refuter capabilities.

Independent verification may involve another model, another provider, a fresh independent session, a human or independently maintained verification mechanisms, according to the nature of the work and approved policy.

Different models and providers can strengthen independence, but must not become universal architectural prerequisites.

Preserve cross-vendor verification as the default for our existing Claude–Codex autonomous workflow.

An independent verdict is evidence for an acceptance decision. It does not grant authority beyond the approved workflow.

### Principle 4 — Guard the one-way doors

Identify consequential, irreversible and difficult-to-reverse actions and decisions before reaching them.

Consider affected systems, people, dependencies, environments, commitments and downstream consequences.

Prefer reversibility where practical.

Protect:

- Verified baselines and recovery points.
- Existing legitimate capabilities and commitments.
- Evidence integrity and confidentiality.
- Permission and authority boundaries.
- Human decision authority.
- The ability to recover from interruption, failure and incorrect decisions.

Apply verification, isolation and permission boundaries proportionate to the consequences.

Exploration, ordinary conversations and disposable prototypes may have lighter verification requirements. They must not unnecessarily endanger protected resources or cross genuine authority boundaries.

Previously granted authority must not silently expand into authority for different circumstances or future actions.

Where a material boundary cannot be established, disclose the limitation and prevent actions that depend on the missing guarantee.

### Principle 5 — Every correction becomes a check

Turn established learning into lasting, repeatable verification wherever practical.

Understand the underlying cause and violated invariant, not merely the reported symptom.

Demonstrate the incorrect behaviour, correct the underlying problem and retain a meaningful check capable of detecting recurrence.

Examine other relevant manifestations of the same underlying cause when evidence justifies doing so.

A correction should not merely make the reported example pass while leaving equivalent manifestations of the defect intact.

Existing checks may be reused where sufficient.

Executable checks are preferred where appropriate, but repeatable inspections, behavioural fixtures and qualitative verification are also legitimate.

Documentation, comments and explanations alone are not enforcement.

Where a failure-before/pass-after check is used, demonstrate that it detects the intended defect or missing capability, rather than an unrelated failure.

The learning cycle must continuously challenge and refine existing understanding:

- Retain what evidence supports.
- Correct what evidence demonstrates to be wrong.
- Eliminate incorrect assumptions and ineffective checks.
- Preserve meaningful evidence and decision history.

Previously accepted does not mean unquestionable.

Agents may learn and correct within their authorised scope. They must not silently redefine approved intent, protected contracts, authority, acceptance criteria or fundamental working principles.

This continuous evidence-driven learning cycle is an application of the five principles, not an additional sixth principle.

## 3. Authority and preservation of intent

The five principles are foundational requirements of our way of working.

Their meaning, purpose and intended effect are authoritative throughout this work.

The foundation, skills, agents, collaboration cycle, project playbooks, QA mechanisms and runtime integrations must support these principles collectively.

Do not adapt the principles to fit the existing implementation. Adapt the implementation where necessary to fulfil the principles.

Implementation decisions are delegated. Redefining the intended outcome is not.

Do not silently:

- Narrow or weaken a principle.
- Substitute a technical mechanism for its broader purpose.
- Omit a principle because it is difficult to implement or verify.
- Introduce exceptions that undermine its effectiveness.
- Invent additional principles or requirements without demonstrated necessity.
- Replace existing capabilities that already support our intended way of working.
- Treat implementation convenience as justification for changing our intent.

In particular, do not reduce:

- Proof to passing tests.
- Real use to artifact generation.
- Independence to the presence of another agent.
- Protection of one-way doors to sandbox checks.
- Learning to accumulating regression tests or instructions.

These mechanisms may support the principles, but they do not fully represent them.

Where an existing implementation cannot adequately support a principle, identify and address the gap rather than redefine the principle.

Where a principle cannot be fully applied or enforced, disclose the limitation. Do not claim equivalent behaviour without evidence.

Where a genuine conflict, limitation or material ambiguity exists, identify it explicitly and present the evidence and available alternatives.

If an implementation choice would materially alter the intended meaning, effectiveness or applicability of the principles, stop that part of the work and present the decision for discussion.

This does not prevent independent reasoning or constructive challenge.

Challenge inadequate implementations, incorrect assumptions and unsupported conclusions, including our own proposals.

Freedom over implementation must coexist with fidelity to the intended purpose.

## 4. Universal and AI-platform-independent application

The principles must remain applicable across:

- Human-driven work.
- AI-assisted work.
- Autonomous agent collaboration.
- Development, platform engineering, infrastructure and operations.
- Research, architecture, analysis, reports, presentations and other deliverables.
- Different projects, disciplines, AI models, providers and future execution environments.

Claude, Codex and ChatGPT are our current participants, not architectural dependencies.

Maintain one authoritative, portable definition of the principles and shared capabilities.

Agent responsibilities must be defined by their purpose and required capabilities, not by particular model names or vendors.

Runtime-specific integrations may adapt:

- Instruction delivery and loading.
- Skill discovery and activation.
- Tool invocation.
- Permission and isolation mechanisms.
- Hooks.
- Session management.
- Usage accounting.
- Runtime capability and recovery signals.

These integrations must preserve the underlying meaning, responsibilities and approved requirements.

Configurable provider defaults are acceptable. Hardcoded provider responsibilities are not.

Fresh independent sessions of the same model remain legitimate where the approved policy permits them.

Where a platform cannot provide an essential capability or enforce a required boundary, explicitly disclose the limitation and prevent execution that depends on the missing guarantee.

Do not silently weaken requirements to accommodate a particular platform.

Do not implement speculative integrations for additional providers.

Establish portable contracts and integration boundaries, and verify them through our currently supported runtimes.

Apply the principles in ordinary interactive work and human collaboration as well as automation.

## 5. Existing skills, reasoning capabilities and actual application

Preserve and build upon our existing foundation, skills and agents, including:

- Sensemaking.
- Technical Lead.
- System Integrity.
- Finding Refuter.
- Natural Technical Language.

Preserve the existing foundation's mentoring, teaching, explanation, advisory and independent reasoning capabilities.

Preserve our communication principles, including clear, natural language, authentic voice and avoidance of corporate jargon.

The five principles are not replacements for these capabilities.

Establish how the existing capabilities collectively support the principles throughout the working cycle.

Investigate the known gap that the autonomous implementer does not receive System Integrity.

Also establish whether other relevant capabilities are missing or ineffective in particular roles or execution paths.

Do not indiscriminately load every skill into every session.

Equally, do not omit relevant capabilities merely to reduce context consumption or simplify implementation.

Distinguish:

- **Availability:** the agent can access the capability.
- **Instruction delivery:** the relevant instructions are actually supplied.
- **Activation:** the relevant capability is engaged.
- **Application:** it demonstrably influences reasoning and behaviour.
- **Enforcement:** applicable requirements cannot be silently bypassed.

Supplying instructions does not demonstrate behavioural compliance.

Verify actual application, particularly where a convenient shortcut would conflict with one of the principles.

All relevant agents must apply the five principles regardless of their assigned responsibilities.

Specialised skills should participate according to the actual needs of the work.

Do not conclude that a skill needs no alignment merely because its existing text appears consistent with a principle. Establish whether the intended behaviour is actually present.

Preserve existing accepted behaviours and useful capabilities.

## 6. Proportionality and scope discipline

The principles are strong. Their application must remain intelligent, contextual and proportionate.

Do not confuse preservation of intent with rigid procedural compliance.

Ordinary conversations, explanations, exploration, brainstorming and reversible prototypes must remain practical and natural.

More consequential work should receive correspondingly stronger reasoning, verification, independent examination and protection.

Reuse existing mechanisms wherever they demonstrably satisfy the intended purpose.

Introduce new mechanisms only to address established gaps.

Do not create unnecessary:

- Skills.
- Agents.
- Architectural layers.
- Abstractions.
- Mandatory rituals.
- Approval steps.
- Review cycles.
- Verification requirements.

Do not introduce a new procedure for every historical defect.

Prefer coherent improvements that address underlying causes and protect meaningful invariants.

Preserve explicit human control over agent initiation and autonomous execution.

Maintain the ability to reason independently and challenge established understanding without generating unnecessary friction.

The objective is better work, not more process.


## 7. How the principles shaped the capabilities

Keep the foundation platform-independent and align existing skills and agent roles where behaviour shows a gap. Shared role definitions carry responsibilities and evidence requirements. Runtime wrappers describe capabilities that actually exist in each environment. Check generated wrappers and installed copies for drift, including before a migration makes an existing consumer depend on a new representation.

A historical correction took six independent examinations. Several rounds found another case of the same error: a value without valid evidence was reported as a number. The final examination looked at the entire class and found no remaining material issue. That experience motivated a correction brief that states the invariant, searches for its other manifestations, distinguishes legitimate differences and shows the retained check fail on the original defect. The [evaluation summary](../evaluation/five-principles-evaluation.md) records how those ideas were tested.

Bring reviewers the intended outcome, actual deliverables and underlying records. Passing summaries can conceal contradictory evidence or an old baseline that masks a regression. A test of a rendered document must reach the rendered document, with an examiner or check able to inspect it. Validate the planned evidence before relying on it. A recovery exercise should cover interruption and resumption under the applicable permissions and preserve established progress. For independently running jobs that create temporary resources, verify ownership at cleanup and exercise failure paths as well as successful cleanup.

A runtime's configured permissions and the effective boundary can differ. Use controls outside the actor and probe them with disposable resources. A probe should demonstrate that the operation was possible in the control condition, then show what the boundary actually blocked. Recheck the profiles, executable and launch path that will be used before starting or resuming. Keep permission to act distinct from the ability to recover afterward.

A fresh reviewer can be independent of the builder's session while sharing the same provider's blind spots. Where a workflow offers multiple reviewer profiles, resolve the profile and verify the applicable permissions before starting, then record the actual profile with the verdict. A provider change mid-run changes the independence claim and needs an explicit decision. This is a design lesson. The reviewed proposal did not demonstrate reviewer fallback.

Compare equivalent work and disclose changes to inputs, tools, runtimes or permissions. Useful measures include preservation of capabilities, defects caught, recovery, reviewer effort, time and runtime-reported usage. Keep missing usage unknown, and keep corrections that intentionally exercise failures separate from straight-through runs when interpreting costs. Quality calibration should include cases a shallow check would pass and a complete check would reject. The evidence supports a human acceptance decision and should show what remains open.
