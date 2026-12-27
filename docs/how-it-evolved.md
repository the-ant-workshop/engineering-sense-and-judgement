# How it evolved

I started with Sensemaking and Natural Technical Language. The first was about understanding what a pile of notes, logs and opinions really says. The second was about writing that down without making it sound more certain, or more polished, than it was.

Then came the question of what a change does to everything around it. That was two skills at first, one for the consequences of an implementation and one for whether the work is sound and worth doing. They kept overlapping, so I merged them into System Integrity. The Technical Lead skill came later, for the choices that are hard to undo.

The first real problem was that the skills often weren't picked up at all. A description like "important technical work" didn't do much. Naming the actual situation did, like reviewing a pull request or finding out why something failed, so that is how the routing is written now. What should always apply went into the foundation.

I also planned a skill for mentoring and tried a third agent that challenged proposals. I kept neither. The foundation already handled mentoring well, apart from answering a quick reminder with a whole reference page, and that only needed a small change in the wording. The agent found nothing the reviewer didn't.

The reviewer had its own problem. When the request hinted at where to look, the review wasn't that independent anymore, so now it asks for the target and the requirement without the hints. Fixes needed work too. The reported place got fixed while the same mistake stayed right next to it, so System Integrity now looks for the other places as well, and asks for an independent look when something relies on the fix.

And at one point I made it too careful. Answers started to list everything that wasn't checked, even when it changed nothing. Now it should raise a doubt where it matters and otherwise just answer.

The results behind this are in [what was tested](testing.md), and the projects that inspired parts of it are in the [acknowledgements](references/README.md).
