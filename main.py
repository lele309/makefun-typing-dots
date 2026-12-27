from pathlib import Path

dots_line = "Three dots. Then nothing. Somewhere out there is a deleted sentence that would have changed my whole week."
dots_target = Path("/output/entry.txt")
dots_target.parent.mkdir(parents=True, exist_ok=True)
dots_target.write_text(dots_line.strip())
