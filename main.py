import os
from pathlib import Path

line = "You treat me like a slot machine — open, stare, close, repeat — hoping snacks respawn, when we both know it's just expired yogurt and emotional-support pickles in here."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(line, encoding="utf-8")
