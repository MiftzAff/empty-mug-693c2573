"""One text message from an empty desk mug at 3 PM."""

from pathlib import Path

LINE = (
    "hey, mug here. empty since noon, starting to feel like a pen "
    "holder with memories. refill me before I tell the keyboard everything."
)


def main() -> None:
    try:
        Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path(__file__).with_name("entry.txt").write_text(
            LINE + "\n", encoding="utf-8"
        )
    print(LINE)


if __name__ == "__main__":
    main()
