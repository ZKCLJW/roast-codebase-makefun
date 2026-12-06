#!/usr/bin/env python3
"""One-line roast of a messy codebase.

Writes a single roast line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, deterministic.
"""
import os

LINE = (
    "The deploy script is a bash file called final-v2-REAL.sh "
    "that only runs on Dave's laptop, and Dave left in March."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
