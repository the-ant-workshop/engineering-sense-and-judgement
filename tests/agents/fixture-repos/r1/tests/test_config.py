from app.config import load


def test_defaults(monkeypatch):
    for name in ["REQUEST_TIMEOUT_S", "MAX_UPLOAD_MB", "SESSION_TTL_MINUTES"]:
        monkeypatch.delenv(name, raising=False)
    assert load() == {"request_timeout_s": 30, "max_upload_mb": 10, "session_ttl_min": 60}
