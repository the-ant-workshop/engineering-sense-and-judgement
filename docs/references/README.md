# Acknowledgements

These are projects I explored while developing Engineering Sense & Judgement. Thanks to the people who made their work available to learn from.

## Early influences on Sensemaking

- **`grill-me`, by satya-janghu.** Using it showed me how a well-placed question can expose an assumption or open up another option. That helped me work out when I wanted Sensemaking to ask another question and when the evidence already gave me enough to stop. [Project](https://github.com/satya-janghu/agent-skills)
- **`skill-creator`, by OpenAI.** I worked out Sensemaking's scope, and when to call on it, partly by looking at how this one defines a skill's job and tests the behaviour it promises. [Project](https://github.com/openai/codex)
- **`meeting-minutes`, from GitHub's Awesome Copilot.** It keeps decisions and open questions tied to their sources. I wanted Sensemaking to do that with different kinds of evidence, even when the accounts contradict each other. [Project](https://github.com/github/awesome-copilot)
- **`architecture-review`, from proflead's Codex Skills Library.** Using it, I saw which facts about a system could change how I understood its design. It also gave me the idea to create my own approach. [Skill](https://github.com/proflead/codex-skills-library/blob/master/skills/architecture/architecture-review/SKILL.md)

## Writing and composition

While developing Natural Technical Language, I looked through some established publications to see how they achieve their goals and where they fall short of what I need. This helped me steer the development in a direction that better fitted my requirements.

- **`plain-language-editor`, by Marketing Skills**, helped me think about translating internal terminology into what it means for the reader. [Project](https://github.com/marketingskills/plain-language-editor)
- **`plain-language`, by arjunprabhulal**, was useful for thinking through what a reader already knows and when to keep, explain or replace a technical term. [Skill](https://github.com/arjunprabhulal/agent-skills/blob/main/skills/docs/plain-language/SKILL.md)
- **`writing-for-readers`, by Mark-Life**, helped shape the checks for sentences that announce structure or repeat a point without adding to it. [Skill](https://github.com/Mark-Life/agent-skills/blob/main/skills/communication/writing-for-readers/SKILL.md)
- **`process-business-writing`, by aleberriz**, gave me another way to look at the order of ideas and what to check on a second pass. [Skill](https://github.com/aleberriz/agent-skills/blob/main/plugins/core-skills/skills/process-business-writing/SKILL.md)
- **Better Documents, by Anil Dash**, helped me think about what a reader needs from a document and where they need to find it. [Project](https://github.com/anildash/better-documents)

### ASD-STE100 writing techniques

ASD-STE100 is a controlled-language standard. [Danyuchn's ASD-STE100 skill](https://github.com/danyuchn/asd-ste100-skill) applies ideas from it to text for agents and other readers who can't easily ask for clarification. That was useful for engineering briefs and runbooks, where reading an instruction in two ways can change what someone does.

I took some of its techniques into Natural Technical Language v3: one term for one thing, naming who does each step, one instruction per sentence, numbered sequences, and the condition before the instruction. So in a rollout, you know what triggers a rollback before you get to that step, and a step without an owner stays visibly unassigned.

Its review checklist also pointed me to stacked hedges and actions written as nouns. The skill looks for those too, without changing the certainty or meaning of the source. Natural Technical Language doesn't aim for formal ASD-STE100 conformance.

Danyuchn's skill was MIT licensed at the revision I reviewed (`c5026c9`), and the ASD-STE100 standard has separate terms.

The collection's [MIT license](../../LICENSE) covers its original work.
