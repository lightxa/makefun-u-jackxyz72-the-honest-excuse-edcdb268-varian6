"""The Honest Excuse: one line, written to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Sorry it's late; I nodded when you gave me the final number, "
    "wrote down something that looks like a tiny chair in blue ink, "
    "and spent today too embarrassed to ask what I'd agreed to."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
