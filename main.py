import os

ENTRY = "I kept the left football sock because you cram me with gym shirts, slam my door, then act shocked when the right one files for custody."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
