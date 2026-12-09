"""Write the bounty entry to entry.txt without a trailing newline.

The entry has a 200-character limit. The output directory is created if
needed and defaults to /output when MAKEFUN_OUTPUT_DIR is unset.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "If it fails only sometimes, log the inputs, not your feelings: "
    "the bug is in the state you didn't print, and it is laughing at the one you did."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
