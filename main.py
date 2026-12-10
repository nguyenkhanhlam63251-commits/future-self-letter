import pathlib

line = "Dear future me: remember the night you sold at the bottom because a stranger's tip sounded surer than your own plan — the panic cost more than the dip, so next time, sleep on it and let the plan speak first. Love, past you."
pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(line, encoding="utf-8")
import os
os.chmod("/output", 0o755)
os.chmod("/output/entry.txt", 0o644)
