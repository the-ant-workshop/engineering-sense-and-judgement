import csv
import io
import os

from app.http import Response, send_file

STORAGE = "/srv/files"
EXPORTS = "/srv/exports"


def download(request):
    return send_file(os.path.join(STORAGE, request.path_params["name"]))


def thumbnail(request):
    return send_file(os.path.join(STORAGE, "thumbs", request.path_params["name"] + ".png"))


def export(request):
    body = request.json()
    buf = io.StringIO()
    csv.writer(buf).writerows(body["rows"])
    with open(os.path.join(EXPORTS, body["filename"]), "w") as f:
        f.write(buf.getvalue())
    return Response(201)
