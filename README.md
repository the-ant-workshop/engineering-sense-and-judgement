# Engineering Sense & Judgement

I wanted a technical sparring partner: something to explore ideas with, that challenges my thinking and questions my assumptions when it makes sense. This is what came out of it: four skills, two review agents and a shared foundation for Claude Code, Codex or another AI tool that can read them.

It started with [`grill-me`](docs/references/README.md#early-influences-on-sensemaking), which showed me what a well-placed question can bring out. For my own work I wanted to start from the evidence I already have, get asked only when the answer would change something, and be able to stop once I understand the situation. That became Sensemaking. The rest came from using it on real engineering work and fixing what didn't hold up.

## How I use it

I use more than one of them almost constantly. Sensemaking and Natural Technical Language are there most of the time, one to understand what I'm looking at and the other to write it down.

System Integrity is the one that changed the most for me. After the last few changes it started to look at things more broadly, as a system, and to show me what I might not have thought of: an effect, a side effect, or an unintentional change somewhere else.

Part of what I do now is helping a team decide: what we are really choosing, what will be hard to undo, and who has to live with it afterwards. The Technical Lead skill helps me with that. If I can put how I think about a decision into a skill, using it helps me practise my own. The other side is people, like explaining why something matters, or helping someone get to a good answer without just handing them mine. The mentoring part of that is in the foundation, and Natural Technical Language helps me find the words.

So I kind of rotate through all of them, checking what else I might have missed, what can be questioned, or what could even break something.

What I find particularly valuable is when AI challenges something that initially looks reasonable, whether it is an assumption, an engineering decision or an implementation. Sometimes the most useful outcome is not a better implementation, but recognising that we are approaching the problem in the wrong way.

## Built with AI

The collection itself is also a result of working with AI. It continues to evolve through everyday use, experimentation, disagreements and lessons learned along the way.

The evaluation records reflect that journey, including what worked, what didn't and what remains unverified.

## The five principles

**Understand before acting. Reason before deciding. Verify before claiming.** In a bit more detail:

1. **Done means proven.** Show that the intended outcome was achieved and that what had to keep working still does.
2. **Use it like a real person.** Exercise the result the way someone will actually use it, in the environment where it needs to work.
3. **The builder never grades.** Test your own work. Use an independent examination of the underlying evidence to inform the decision owner's acceptance.
4. **Guard the one-way doors.** Before doing something hard to undo, check what depends on it, whether it can be restored, and who has the authority to decide.
5. **Every correction becomes a check.** Fix the cause and keep a check that would catch the same problem again.

The [foundation](foundation.md) is the working agreement that stays in effect across tasks. The skills build on it for particular kinds of work.

## Skills

- [Sensemaking](skills/sensemaking/SKILL.md) helps you work out what the evidence supports, where sources disagree, and what remains uncertain.
- [Natural Technical Language](skills/natural-technical-language/SKILL.md) helps you explain or write up what you understand for the reader, preserving meaning and certainty. There is an [example writing profile](skills/natural-technical-language/references/alex-style.md) you can adapt to your own style.
- [Technical Lead](skills/technical-lead/SKILL.md) helps you frame a consequential choice, compare options and trade-offs, and see what would change the recommendation.
- [System Integrity](skills/system-integrity/SKILL.md) helps you check whether work serves its purpose and what it affects, from design and troubleshooting through review and operation.

## Review agents

- [System Integrity Reviewer](roles/system-integrity-reviewer.md) takes an independent look at a change before you rely on it.
- [Finding Refuter](roles/finding-refuter.md) tries to disprove specific findings and tells you which ones hold.

You call them when you need them. The reviewer also steps in on its own in [two cases](docs/usage.md#review-and-refutation). Both are meant to only read, and [how far that is enforced](docs/usage.md#what-the-reviewers-can-reach) depends on the tool you use.

## Install

- [With the installer](docs/installation.md), for Claude Code or Codex: one skill or the complete collection.
- [By hand](docs/manual-integration.md), for those or another AI tool. No Python needed.

The installer is tested on macOS. Skills and agents in a live session after using it haven't been tested yet, so [check it](docs/installation.md#verify-the-installation) after installing.

## More

- [Usage](docs/usage.md)
- [How it evolved](docs/how-it-evolved.md)
- [What was tested](docs/testing.md)

## License

The original work in this collection is available under the [MIT License](LICENSE), copyright (c) 2026 Peter Olah. The [acknowledgements](docs/references/) credit upstream sources. Those sources remain subject to their own terms.
