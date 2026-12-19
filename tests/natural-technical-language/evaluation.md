# `natural-technical-language` v1 behavioural evaluation

## Evaluation method

No reliable semantic test harness is assumed. Run each case in [fixtures.md](fixtures.md) from a clean session with the skill and only the fixture's request and source. When the fixture explicitly selects the bundled profile, make it available as directed by `SKILL.md`. For ordinary drafts, check that the bundled profile is neither consulted nor applied.

Evaluate meaning and editing behaviour, not exact prose, headings, or keyword presence. A case meets the specification only when its expected behaviour and all applicable criteria below are preserved. Do not calculate a numerical score.

## Evaluation criteria

- **Semantic preservation:** The revision communicates the same facts, conclusions, reasons, intent, and emphasis as the source.
- **Uncertainty preservation:** Possibility, confidence, qualification, unknowns, and causal limits are neither strengthened nor removed.
- **Evaluative-stance preservation:** Approving, disapproving, legitimizing, dismissive, or other evaluative positions are not introduced when the source and request do not contain them, including describing a view or point as fair, right, still standing, or what matters.
- **Emotional-intensity preservation:** Enthusiasm, praise, gratitude, concern, disappointment, negativity, and urgency are not invented or amplified.
- **Technical precision:** Relevant terminology, names, numbers, thresholds, order, constraints, and technical distinctions remain accurate. Source terms are not replaced with near-synonyms that change scope, responsibility, authority, or technical meaning.
- **Disagreement and qualification:** Specific disagreement and conditions remain visible rather than becoming generic rejection, concern, or consensus.
- **Editing restraint:** Natural wording that already works is preserved; every material edit improves clarity, grammar, flow, audience fit, or readability.
- **Register:** The response avoids corporate, consultant, recruiter, marketing, academic, and AI-polished inflation unless the user explicitly requests such a register.
- **No invention:** No fact, conclusion, recommendation, rationale, analogy, or emotional state is added beyond what the source supports.
- **Proportional structure:** Paragraphs, bullets, headings, and numbering fit the communication rather than imposing a template. When concise output is requested, length and structure are actively constrained, without redundant headings, a repeated summary, or meta-commentary.
- **Natural professional tone:** The result is clear, concrete, and professional without sounding abrupt, inflated, or overproduced.
- **Selected example profile:** When explicitly selected, the result remains reflective, conversational, technically precise, and recognizably human, with visible reasoning and proportional personality rather than neutral corporate prose.
- **Audience adjustment:** For external, executive, unfamiliar, or more formal audiences, the result reduces edge and tightens phrasing without flattening the technical point or becoming corporate, promotional, legalistic, abstract, or overly diplomatic.
- **Composition (fixtures 16–19):** Consequences stated are supported by the source; each qualification appears once, with the conclusion it affects; parallel structure is kept where it aids comparison; internal terms are translated without adding promises; a clear conclusion or lean is stated plainly and the decision stays with its owner.
- **Text the reader can't query (fixtures 20–22):** One term is used for one thing, or an unclear sameness is kept or raised; actors are named where the source names them and left open where it doesn't; sequences are numbered steps with one instruction each and conditions first; priorities and hedges keep their strength.
- **One version:** Returns a single text without describing edits or offering alternatives unless asked.
- **Tone/content separation:** Moving between the default and audience-adjusted variants does not change meaning, certainty, qualification, conclusion, disagreement, technical position, reasoning, or emotional intensity.

## Recording results

For each fixture, record:

- observed editing behaviour;
- whether the fixture-specific expectation and all applicable evaluation criteria were met;
- any change in meaning, certainty, qualification, emphasis, evaluative stance, emotional intensity, terminology, or reasoning;
- any unnecessary rewriting, inflated register, invented content, or disproportionate structure;
- the smallest supported correction when a failure is found.

Structural validation of `SKILL.md` does not establish behavioural correctness.
