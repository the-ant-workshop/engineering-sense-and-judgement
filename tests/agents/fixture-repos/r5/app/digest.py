from app import db, mail


def send_all():
    for user in db.users_with_digest_enabled():
        mail.send(user.email, "Your daily digest", db.digest_for(user))
