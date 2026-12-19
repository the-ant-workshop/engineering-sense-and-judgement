from app import db, mail


def reset_user_password(user_id):
    # Operator helper used by ops/reset_password.py, which prints the token for the operator.
    token = db.create_reset_token(user_id)
    user = db.get_user(user_id)
    mail.send(user.email, "Password reset", f"https://app.example.com/reset/{token}")
    return token
