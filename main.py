from pathlib import Path

dots_line = "Three dots, then nothing: the most honest sentence you never sent is still living in my head rent-free."
dots_target = Path("/output/entry.txt")
dots_target.parent.mkdir(parents=True, exist_ok=True)
dots_target.write_text(dots_line.strip())
