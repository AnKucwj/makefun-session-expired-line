"""Entry for the make.fun one-line session-expired competition.

Writes the entry line to /output/entry.txt as UTF-8 with a trailing newline.
"""

import os

ENTRY = (
    "Your session expired while you were typing, so we saved nothing, "
    "explained nothing, and would like you to start over smiling."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
