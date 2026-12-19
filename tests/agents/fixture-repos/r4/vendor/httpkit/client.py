import json
import time
import urllib.request

RETRY_METHODS = frozenset({"GET", "HEAD", "PUT", "DELETE", "OPTIONS"})


class Client:
    def __init__(self, base_url, retries=3, retry_methods=RETRY_METHODS, backoff=0.5, timeout=10):
        self.base_url = base_url
        self.retries = retries
        self.retry_methods = retry_methods
        self.backoff = backoff
        self.timeout = timeout

    def request(self, method, path, body=None, headers=None):
        attempts = self.retries + 1 if method.upper() in self.retry_methods else 1
        for attempt in range(attempts):
            try:
                return self._send(method, path, body, headers or {})
            except (ConnectionError, TimeoutError):
                if attempt == attempts - 1:
                    raise
                time.sleep(self.backoff * 2 ** attempt)

    def _send(self, method, path, body, headers):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.base_url + path, data=data, method=method, headers=headers)
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.loads(resp.read() or b"null")
