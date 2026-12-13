# SPDX-License-Identifier: MIT
# Somewhere out there, a five-minute fix is still quietly filing for overtime.
import os
from pathlib import Path

LINE = "The config needed one line to print 'hello world'; the other 399 are witnesses who'll swear it worked when I left."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
