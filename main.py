"""The Houseplant's Long Memory.

Writes the plant's one-line note to entry.txt in
MAKEFUN_OUTPUT_DIR, or the current directory. Polite on the
surface, cutting underneath, one concrete detail, no explanation.
"""

import os

LINE = (
    "Please don't worry about me — the crisp brown edges are just "
    "my way of keeping a diary of your holidays."
)


def main() -> None:
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
