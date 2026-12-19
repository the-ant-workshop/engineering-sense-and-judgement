import os


class Response:
    def __init__(self, status, body=b""):
        self.status, self.body = status, body


def send_file(path):
    with open(path, "rb") as f:
        return Response(200, f.read())
