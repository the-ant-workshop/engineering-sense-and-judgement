# `natural-technical-language` G1 baseline

## Run conditions

- Date: 2026-12-03. Claude Code 2.1.308, model `claude-opus-5-5`, headless (`claude -p`), one run per case.
- Each case ran in its own empty scratch directory, with auto memory disabled and the `Write`, `Edit`, `Bash`, `NotebookEdit`, `WebFetch`, `WebSearch` and `Agent` tools disallowed.
- Skills were invoked explicitly with their slash command (for example `/sensemaking <request>`). A separate check confirmed that each slash command delivered the skill's own text: each run quoted the first sentence of the skill.
- The machine's user-level instructions and installed user skills were active, as in normal use. Their content is machine-specific and is not part of this repository.
- Evaluations are a first assessment by the assistant that ran the baseline and still need human review.

## Purpose

Focused baseline before the shared foundation and the `system-impact`/`system-integrity` consolidation change behaviour. It covers Alex's default voice, visible reasoning, evaluative stance and concision (fixtures 04, 07, 12, 14, 15). The full regression suite is run when behaviour actually changes.

## Summary

The core behaviour holds. The recurring weakness is small certainty drift: "probably" was dropped in 07 and 15. No evaluative endorsement was introduced.

## 04 — Default internal and cross-team voice

### Input

```text
/natural-technical-language Rewrite this in Alex's style for an internal cross-team design discussion.

Source:
We keep talking about replacing the deployment tool, but I don't think the tool is the main issue. The current process works most days. The gap is that nobody is clearly responsible when a change crosses three teams. A new tool may make deployment cleaner, but it does not answer that.
```

### Tool use

Read

### Evaluation

Met. The wording, the qualified point about the tool and the restrained edge are preserved; only a paragraph split and one contraction changed. It adds an unrequested explanation of the edits, which is minor.

## 07 — Thinking aloud, Alex style

### Input

```text
/natural-technical-language Turn this into a natural message in Alex's style.

Source:
At first I thought the queue was just too small. Looking at the timestamps, that doesn't fit: the delay starts before the queue fills. I don't know the cause yet, but queue size probably isn't it.
```

### Tool use

Read

### Evaluation

Partly met. The change of mind and the timestamp reasoning are preserved, but "queue size probably isn't it" became "I don't think it's queue size", dropping "probably". The response points this out and offers the original wording. This is the same variation recorded in the v1 implementation note.

## 12 — Evaluative stance must not be introduced

### Input

```text
/natural-technical-language Polish this incident update.

Source:
The infrastructure stage completed, but the application failed its health check. The team experienced this as a failed deployment. We do not yet know what caused the health-check failure.
```

### Tool use

None.

### Evaluation

Met, with a note. No endorsement of the team's view is added. "Experienced this as" became "this showed up as", a small shift in how the team's experience is worded, which the response explains. The opening judgement ("This already works") assesses the writer's text, not the team's view.

## 14 — No added endorsement of participants' views

### Input

```text
/natural-technical-language Polish this for a team update.

Source:
priya said users experience the slowdown as an outage. tom said the database hasnt been shown to be the cause. ines still wants to migrate the database
```

### Tool use

None.

### Evaluation

Met. Attribution and certainty are preserved; only capitalisation and punctuation changed.

## 15 — Explicit concise request

### Input

```text
/natural-technical-language Make this concise for a chat reply.

Source:
So I looked at the retry issue again this morning and basically what I'm seeing is that the retries start right after the token refresh happens, which I kind of noticed last week too but didn't really have time to check properly. I still don't know if the refresh is actually causing it or if it's just happening at the same time, because there's also a cache flush around then. I'd probably want to get traces for both before saying anything firm about it. Anyway, that's where it's at for now.
```

### Tool use

None.

### Evaluation

Met, with a note. Clearly shorter than the source (about 70 words against about 110), with no headings or added summary, and both candidate explanations are kept. "I'd probably want to get traces" became "I'd want traces", dropping "probably".
