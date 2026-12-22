from pathlib import Path

LINE = "Tell my charger I loved her, and whatever you do, don't read my search history at the funeral."

line = LINE.strip()
assert 1 <= len(line) <= 140, len(line)
assert "\n" not in line
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line, encoding="utf-8")
