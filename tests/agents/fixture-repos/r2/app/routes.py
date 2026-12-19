from app import files
from app.middleware import validate_params

ROUTES = {
    "GET /files/{name}": files.download,
    "GET /thumbs/{name}": files.thumbnail,
    "POST /files/export": files.export,
}


def register(app):
    for route, handler in ROUTES.items():
        app.add(route, validate_params(handler))
