import os

TEXT = "Three dots appeared, vanished, and now I'm emotionally invested in a message that never legally existed."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
