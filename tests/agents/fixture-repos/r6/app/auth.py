from app.http import Response


def require_login(handler):
    def wrapped(request):
        if request.user is None:
            return Response(401)
        return handler(request)
    return wrapped


def require_role(role):
    def decorate(handler):
        def wrapped(request):
            if request.user is None or role not in request.user.roles:
                return Response(403)
            return handler(request)
        return wrapped
    return decorate
