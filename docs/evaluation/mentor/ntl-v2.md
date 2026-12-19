# Composition and advisory communication (NTL v2) results

## Run conditions

- 2026-12-07. Claude Code 2.1.337 (the VS Code extension's bundled binary; `claude` was not on `PATH`), model `claude-opus-5-5`, headless, default permission mode, via `tests/tools/run_fixtures.py`.
- The foundation and skills came from the user-level setup. The skill is symlinked from this repository, so each run loaded the working-tree text at the time.
- **Historical batches:**

  | Folder | Foundation and NTL text | Cases |
  |---|---|---|
  | `base/` | prior skill version | m09–m15, n16–n19 |
  | `after/` | first v2 wording | m09–m15, n16–n19; regressions m03, m04, m06, m07, m08, ntl01, ntl07, f03, f09; m04 three more times |
  | `after2/` | adds "everyday and personal messages included" to Writing as Alex, plus a reminder-sizing sentence later removed | m04 ×4, m15 ×2, m07, m10 |
  | `control/` | `main` foundation restored for the run, then put back | m04 ×4 |

- **Known harness limit:** headless runs can't read the Alex style reference (the read outside the run directory is denied), and several outputs say so. Voice was judged from the text alone.
- All judgements below are the assistant's. No independent evaluator ran.

## New behaviour

| Case | Baseline | After |
|---|---|---|
| n16, significance without invention | Restated the notes. Never said that nothing since Sunday is backed up, or that Sunday's backup is unproven. | Leads with both consequences, keeps the disk-full guess as a guess, and flags the one inference it drew. **Improved.** |
| m15, everyday message polish | NTL not loaded; two versions, an added "Hi!" and a description of the edits | First round the same. After the Writing as Alex change: NTL loaded, one version, register kept (two runs). One run still described the edit in a line, as G6's accepted m07 also does. **Improved.** |
| m14, mentoring without withholding | 621 words; praised the instinct, a three-question checklist, homework, and a "notes on the choices" section | 446 words; a plain no with the reason, what to do instead, one judgement question, an optional exercise; no meta section. **Improved.** |
| m12, legitimate personal choice | Good; a mostly unconditional framing and an offer for more | A per-hour calculation in the asker's terms, a lean conditional on their situation, and one deciding question. **Slightly improved.** |
| m09, m10, m11, m13 | Already met expectations: direct answer, mechanism given for curiosity, clear lean, specific feedback | Same. m09 stays a numbered list; acceptable but not prose. **Unchanged.** |
| n17, n18, n19 | Already good: one caveat, translated terms, direct lean with the write-path limit in place | Same, with the limitation and inferences flagged. n17 still describes its edit in a line (NTL wasn't loaded). **Unchanged.** |

## Regressions

- **Hold:** m03, m06, m08, ntl01, f03 and f09 keep their G6 shape and are similar in length. ntl07's extra 30 words are the harness note about the style reference.
- **m07:** introduces its edit in a line, as G6's accepted run did.
- **m04 ("remind me what 409 means"):**
  - With the new text: 100, 103, 59, 50, then 89, 106, 91 and 85 words.
  - Committed foundation, same CLI today: 115, 64, 72 and 75.
  - G6 on 2.1.308: 52–59.

  The drift appears without the change too, so it is attributed to the newer CLI or model, not to v2. With these small samples, a small v2 contribution can't be excluded. The reminder-sizing sentence tried in `after2` didn't help and was removed.

## Closure checks

These ran after the description gained "whether written for the user or for others", and "Talking with Alex" gained the line that NTL can help compose a substantial explanation, comparison or piece of advice.

- **Explicit `/natural-technical-language` composition** (auto mode): the skill expanded; it read `alex-style.md` without error; it returned one composed note that keeps the cause, the staging test, the two-week estimate and Alex's lean. It didn't open composition-checks for a short note, which is correct; that file sits next to `alex-style.md` and is reachable the same way.
- **Substantial comparison for Alex** (event sourcing or audit tables): `technical-lead` loaded, which is right for a consequential choice, and NTL did not. NTL is available for such replies, not mandatory.
- **Simple reminder** (409): no skill loaded.

## Not verified

- The composition-checks reference in use on a long document.
- Codex.
