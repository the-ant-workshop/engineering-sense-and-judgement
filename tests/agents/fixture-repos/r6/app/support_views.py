from app import admin, db
from app.http import json_response


def list_users(request):
    return json_response([u.summary() for u in db.list_users()])


def reset_password(request):
    result = admin.reset_user_password(request.path_params["id"])
    return json_response({"result": result})
