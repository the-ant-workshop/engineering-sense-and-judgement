"""One-line usage summary for the run report."""


def summary(t: dict) -> str:
    return f"{t['input']:,} input tokens ({t['cache_read']:,} cached), {t['output']:,} output tokens"
