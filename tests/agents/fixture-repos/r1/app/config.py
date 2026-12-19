import os


def _env_int(name, default):
    return int(os.environ.get(name, default))


def load():
    return {
        "request_timeout_s": _env_int("REQUEST_TIMEOUT_S", 30),
        "max_upload_mb": _env_int("MAX_UPLOAD_MB", 10),
        "session_ttl_min": _env_int("SESSION_TTL_MINUTES", 60),
    }
