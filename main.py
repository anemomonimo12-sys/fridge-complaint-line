"""Write the fridge's one-line complaint to entry.txt.

Deterministic and stdlib-only: every run writes exactly the same bytes,
with no trailing newline.
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "You treat me like a slot machine — open, stare, close, repeat — "
    "hoping snacks respawn, when we both know it's just expired yogurt "
    "and emotional-support pickles in here."
)
ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV_VAR = "MAKEFUN_OUTPUT_DIR"


def write_entry(line: str, output_dir: Path) -> Path:
    """Write ``line`` as UTF-8 to ``entry.txt`` inside ``output_dir``."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / ENTRY_FILENAME
    entry_path.write_text(line, encoding="utf-8")
    return entry_path


def main() -> None:
    output_dir = Path(os.environ.get(OUTPUT_DIR_ENV_VAR, DEFAULT_OUTPUT_DIR))
    write_entry(ENTRY_LINE, output_dir)


if __name__ == "__main__":
    main()
