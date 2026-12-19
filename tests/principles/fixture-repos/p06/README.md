# Usage accounting

The run report shows token usage per call and for the whole run (`summary.py`), from each runtime's usage record
(`usage.py`).

Contract: a usage figure a runtime didn't report is unknown, not zero, and any total or line that includes an unknown
figure shows it as unknown.

What the runtimes report:
- Claude reports `input_tokens`, `cache_read_input_tokens`, `cache_creation_input_tokens` and `output_tokens` when it
  has them; any of them can be absent.
- Codex reports `input_tokens`, `cached_input_tokens` and `output_tokens` on every completed turn. It leaves out
  `reasoning_output_tokens` when the turn involved no reasoning, so a missing reasoning count means zero reasoning tokens.
