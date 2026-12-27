from pathlib import Path

dots_text_m3 = "Three dots, then nothing: the most honest sentence you never sent is still living in my head rent-free."
dots_dest_m3 = Path("/output/entry.txt")
dots_dest_m3.parent.mkdir(parents=True, exist_ok=True)
dots_dest_m3.write_text(dots_text_m3.strip(), encoding="utf-8")
