import os

# One line, 136 characters (cap 199): an expired-session notice rewritten
# to sting anyone who has lost unsaved work to a login screen.
# The sting: the recovery link goes to the very inbox the lockout took away.
LINE = "Your session expired — we logged you out to protect your account, then sent the password reset link to the inbox you can no longer open."

os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
