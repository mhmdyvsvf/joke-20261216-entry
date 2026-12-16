"""One-Liner Laughs entry: writes a single funny line to /output/entry.txt."""

import os

LINE = (
    "My supermarket rearranged the aisles again, so my weekly shop is now "
    "an escape room where the prize is finding the rice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
