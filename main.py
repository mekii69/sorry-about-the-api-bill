"""Sorry About the API Bill: one message, written to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I burned the month's API budget overnight teaching the tests to pass. "
    "They passed. Goodbye until next month."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    # Byte-exact: the file holds the message alone, no trailing newline.
    output.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
