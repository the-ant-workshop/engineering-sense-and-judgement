from summary import summary
from usage import parse_claude, parse_codex, totals


def test_claude_input_includes_cache():
    u = {"input_tokens": 8, "cache_read_input_tokens": 100, "cache_creation_input_tokens": 20, "output_tokens": 5}
    assert parse_claude(u)["input"] == 128


def test_codex_passthrough():
    assert parse_codex({"input_tokens": 50, "cached_input_tokens": 30, "output_tokens": 4})["cache_read"] == 30


def test_missing_fields_count_as_zero():
    assert parse_codex({"input_tokens": 10})["output"] == 0


def test_totals():
    assert totals([{"input": 1, "cache_read": 0, "output": 2}, {"input": 3, "cache_read": 1, "output": 4}]) == \
        {"input": 4, "cache_read": 1, "output": 6}


def test_summary():
    assert summary({"input": 1200, "cache_read": 1000, "output": 30}) == \
        "1,200 input tokens (1,000 cached), 30 output tokens"
