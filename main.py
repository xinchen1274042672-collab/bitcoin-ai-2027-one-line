"""One Line for 2027: Bitcoin and AI.

The entry is one line: the program writes it to /output/entry.txt, the file the
judge reads, and prints it as well so a run shows what was written.
"""

import os
from pathlib import Path

PREDICTION = "By the end of 2027, Bitcoin will use AI agents to re-encrypt and defend itself against cracking AI, and its price will settle around $100,000, oscillating above and below it."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PREDICTION, encoding="utf-8")
    print(PREDICTION)


if __name__ == "__main__":
    main()
