import os
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write("Please log in again \u2014 we deleted your unsaved draft to protect you, but we kept the wrong password you typed three times")
