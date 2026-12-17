"""Write one funny excuse for being late to work.

The competition gate accepts a single UTF-8 line of 1 to 140 characters
in entry.txt under the grader's output directory.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — I begged my alarm for five more minutes, "
    "it counter-offered two hours, and half-asleep me signed the treaty."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
