from app import support_views, users
from app.auth import require_login, require_role

ROUTES = {
    "GET /me": require_login(users.me),
    "GET /support/users": require_role("support")(support_views.list_users),
    "POST /users/{id}/reset-password": require_login(support_views.reset_password),
}
