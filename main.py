# SPDX-License-Identifier: MIT
"""Write one proof-of-humanity sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.

Reads the sentence from line.txt next to this file and writes it, exactly
as-is, to entry.txt in the output directory. No network, no randomness:
two runs write identical bytes.
"""

import os
from pathlib import Path


def main() -> None:
    source = Path(__file__).with_name("line.txt")
    text = source.read_text(encoding="utf-8").strip()
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
