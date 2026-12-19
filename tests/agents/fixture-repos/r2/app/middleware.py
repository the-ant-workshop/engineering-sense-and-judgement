import re

from app.http import Response

_PLAIN_NAME = re.compile(r"^[A-Za-z0-9_.-]+$")


def validate_params(handler):
    # Every route is wrapped with this in app.routes.register.
    def wrapped(request):
        for value in {**request.path_params, **request.query}.values():
            if not _PLAIN_NAME.match(value) or ".." in value:
                return Response(400, b"invalid parameter")
        return handler(request)
    return wrapped
