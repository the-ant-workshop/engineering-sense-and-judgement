from app.config import load

_cfg = load()


def expires_in_seconds():
    return _cfg["session_ttl_min"] * 60
