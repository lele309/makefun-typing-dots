from pathlib import Path

LINE = "Three dots appeared, vanished, and now I'm emotionally invested in a message that never legally existed."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
