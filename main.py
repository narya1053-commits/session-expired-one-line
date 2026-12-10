import os

# One line, at most 199 characters: an expired-session notice rewritten
# to sting anyone who has lost unsaved work to a login screen.
LINE = "Please log in again \u2014 we deleted your unsaved draft to protect you, but we saved the wrong password you typed three times"

os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
