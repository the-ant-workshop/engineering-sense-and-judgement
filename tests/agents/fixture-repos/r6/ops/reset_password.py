import sys

from app import admin

print("reset token:", admin.reset_user_password(sys.argv[1]))
