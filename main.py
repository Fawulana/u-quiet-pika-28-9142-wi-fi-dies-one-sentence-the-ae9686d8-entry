"""Write one funny sentence: the backup plan for when the Wi-Fi dies."""

import os

LINE = (
    "When the Wi-Fi dies, I'll host a living-room talent show where "
    "everyone performs the last video they watched from memory, "
    "including the ads they tried to skip."
)


def write_line(path: str) -> None:
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        write_line("/output/entry.txt")
    except OSError:
        write_line("entry.txt")


if __name__ == "__main__":
    main()
