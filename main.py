"""Write this entry's one line of text for make.fun."""

import os
import sys
from pathlib import Path

TEXT = (
    "The file is called final_v8. It's the same as v7, which is the same as "
    "final_REAL. I renamed it so you'd stop opening the old one in standup."
)


def output_folder() -> Path:
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return Path(folder if folder else "/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    target_dir = output_folder()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
