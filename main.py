"""Write the one-line honest excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I missed the 8:12 train because I went back for my laptop charger, "
    "found it already in my bag, then ran back and watched the train leave "
    "with my coffee still on the bench."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
