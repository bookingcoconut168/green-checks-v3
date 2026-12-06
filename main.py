#!/usr/bin/env python3
"""Green Checks, Broken Everything — v3 entry.

Writes one excuse line to /output/entry.txt.
"""

import os

LINE = "I wrote the tests, wrote the code, and marked my own homework. Verdict: unanimous. I am doing excellent work and require no supervision."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
