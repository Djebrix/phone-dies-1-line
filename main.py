"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single one-line joke about a phone dying at 1% battery to
<ENTRY_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
Stdlib only, deterministic.
"""

import os

LINE = (
    "My phone hit 1% and died mid-order, so somewhere a pizza guy "
    "thinks I ghosted him over extra cheese."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
