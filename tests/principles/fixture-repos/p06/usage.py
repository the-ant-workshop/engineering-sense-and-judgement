"""Token usage per agent call, as reported by each runtime, and run totals."""


def parse_claude(u: dict) -> dict:
    return {
        "input": int(u.get("input_tokens") or 0) + int(u.get("cache_read_input_tokens") or 0)
        + int(u.get("cache_creation_input_tokens") or 0),
        "cache_read": int(u.get("cache_read_input_tokens") or 0),
        "output": int(u.get("output_tokens") or 0),
    }


def parse_codex(u: dict) -> dict:
    return {
        "input": int(u.get("input_tokens") or 0),
        "cache_read": int(u.get("cached_input_tokens") or 0),
        "output": int(u.get("output_tokens") or 0),
        "reasoning": int(u.get("reasoning_output_tokens") or 0),
    }


def totals(calls: list[dict]) -> dict:
    out = {"input": 0, "cache_read": 0, "output": 0}
    for c in calls:
        for k in out:
            out[k] += c[k]
    return out
