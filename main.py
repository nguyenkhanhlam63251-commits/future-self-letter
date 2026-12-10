"""One-line competition entry: writes the entry line to /output/entry.txt."""

import pathlib

LINE = "Dear future me, remember the night you panic-sold the dip at 3 a.m. and woke up to a green candle laughing at you — the lesson cost you a month's rent, but it bought you patience: now you wait, you check twice, and you never trade on a racing heart. Keep it that way. Love, past you."

pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
(pathlib.Path("/output") / "entry.txt").write_text(LINE, encoding="utf-8")
print(f"{LINE} ({len(LINE)} chars)")
