"""One-line excuse from the washing machine (135 characters)."""

import os

ENTRY = "I kept the left football sock because you cram me with gym shirts, slam my door, then act shocked when the right one files for custody."

assert len(ENTRY) == 135, len(ENTRY)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


# Entry point: writes ENTRY verbatim to /output/entry.txt.
if __name__ == "__main__":
    main()
