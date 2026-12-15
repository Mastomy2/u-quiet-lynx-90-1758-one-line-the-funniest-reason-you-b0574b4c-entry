"""One Line: The Funniest Reason You Are Running Late Today.

Writes a single deterministic excuse to /output/entry.txt.
No network, no dependencies.
"""

import os

LINE = (
    "Sorry I'm late: a spider webbed my front door shut overnight, "
    "so I climbed out a window rather than become a homewrecker."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
