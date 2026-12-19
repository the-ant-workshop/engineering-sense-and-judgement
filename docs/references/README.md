# Acknowledgements

These are projects I explored while developing Engineering Sense & Judgement. Thanks to the people who made their work available to learn from.

## Early influences on Sensemaking

- **`grill-me`, by satya-janghu.** Using it showed me how a well-placed question can expose an assumption or open up another option. That helped me work out when I wanted Sensemaking to ask another question and when the evidence already gave me enough to stop. [Project](https://github.com/satya-janghu/agent-skills)
- **`skill-creator`, by OpenAI.** I looked at how it frames the job of a skill and tests the behaviour it promises. That helped me think through Sensemaking's scope and when to call on it. [Project](https://github.com/openai/codex)
- **`meeting-minutes`, from GitHub's Awesome Copilot.** It gave me a concrete example of keeping decisions and open questions tied to their sources. I wanted Sensemaking to preserve that traceability across different kinds of evidence, including conflicting accounts. [Project](https://github.com/github/awesome-copilot)
- **`architecture-review`, from proflead's Codex Skills Library.** Exploring and using it helped me see which facts about a system could change how I understood its design. That experience seeded the idea of creating my own approach, one that better suited my requirements, engineering judgement and way of working. [Skill](https://github.com/proflead/codex-skills-library/blob/master/skills/architecture/architecture-review/SKILL.md)

The [Sensemaking contract](../design/sensemaking-v1-behavioural-contract.md) records how those questions were resolved for this collection.

## Writing and composition

As Natural Technical Language grew from rewriting to composition, I used established plain-language techniques to organise text around what the reader needs to understand or do. The guides below helped me choose and apply those techniques. The [composition design note](../design/natural-technical-language-v2-composition.md#research-provenance) explains how they fit the skill's requirements for evidence, certainty and decision authority.

- **`plain-language-editor`, by Marketing Skills**, helped me think about translating internal terminology into what it means for the reader. [Project](https://github.com/marketingskills/plain-language-editor)
- **`plain-language`, by arjunprabhulal**, was useful for thinking through what a reader already knows and when to keep, explain or replace a technical term. [Skill](https://github.com/arjunprabhulal/agent-skills/blob/main/skills/docs/plain-language/SKILL.md)
- **`writing-for-readers`, by Mark-Life**, helped shape the checks for sentences that announce structure or repeat a point without adding to it. [Skill](https://github.com/Mark-Life/agent-skills/blob/main/skills/communication/writing-for-readers/SKILL.md)
- **`process-business-writing`, by aleberriz**, gave me another way to look at the order of ideas and what to check on a second pass. [Skill](https://github.com/aleberriz/agent-skills/blob/main/plugins/core-skills/skills/process-business-writing/SKILL.md)
- **Better Documents, by Anil Dash**, helped me think about what a reader needs from a document and where they need to find it. [Project](https://github.com/anildash/better-documents)

### ASD-STE100 writing techniques

ASD-STE100 is a controlled-language standard. [Danyuchn's ASD-STE100 skill](https://github.com/danyuchn/asd-ste100-skill) applies ideas from that standard to text for agents and other readers who cannot easily ask for clarification. That application was useful for engineering briefs and runbooks, where a second reading of an instruction can change what someone does.

I adopted selected techniques in Natural Technical Language v3. Keeping one term for each concept helps readers see when two steps refer to the same component. Naming the actor and putting each instruction in its own sentence make actions and responsibilities easier to follow. Numbering a sequence and putting the condition before the instruction help readers see when each step applies. In a rollout, for example, the trigger for rollback should be clear before the rollback step, and an unassigned step should stay visibly unassigned.

The upstream review checklist also pointed me to stacked hedges and actions written as nouns. Natural Technical Language uses those as editing cues while keeping the certainty and meaning of the source. These techniques sit alongside the skill's broader guidance on audience, voice and scope. Formal ASD-STE100 conformance is outside the skill's scope.

The [v3 evaluation](../evaluation/natural-technical-language/v3.md) covers the resulting writing behaviour. The upstream linter was outside that evaluation. The upstream skill was MIT licensed at the revision reviewed (`c5026c9`), and the ASD-STE100 standard has separate terms.

The collection's [MIT license](../../LICENSE) covers its original work.
