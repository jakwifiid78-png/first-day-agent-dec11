"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes the one-line advice to /output/entry.txt for judging.
"""

import os

LINE = (
    "Keep a tiny notebook from hour one: names, promises, and every "
    "'I don't know' — tomorrow-you has no memory of today."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
